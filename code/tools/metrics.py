"""Deterministic metric computation and budget allocation solver."""

from __future__ import annotations

import math
import re
from collections import defaultdict
from typing import Any

_SIGNED_CONTRIB_RE = re.compile(
    r"Contribution is \$([0-9]+(?:\.[0-9]+)?)\s+per qualifying order",
    re.IGNORECASE,
)


def extract_signed_contribution(ad_limit: dict[str, Any] | None) -> float | None:
    """Extract signed per-order contribution from an approved ad_limits.reason."""
    if not ad_limit:
        return None
    reason = ad_limit.get("reason") or ""
    if "not approved" in reason.lower():
        return None
    m = _SIGNED_CONTRIB_RE.search(reason)
    if not m:
        return None
    return float(m.group(1))


def evaluate_secondary_limit(
    value: float | None,
    operator: str,
    limit_pct: float,
    status: str = "confirmed",
) -> bool | None:
    """Evaluate whether a confirmed secondary metric passes the client's limit."""
    if status != "confirmed" or value is None:
        return None
    if operator == "<=":
        return value <= limit_pct + 1e-9
    if operator == ">=":
        return value >= limit_pct - 1e-9
    raise ValueError(f"Unsupported secondary_operator: {operator!r}")


def compute_primary_metric(
    objective: str,
    spend_usd: float,
    qualifying_outcomes: int | None,
    outcome_status: str,
    outcome_value_usd: float | None = None,
    incentive_cost_usd: float | None = None,
) -> dict[str, Any]:
    """Compute the primary decision metric dict: {name, value, unit, status}."""
    if objective == "cost_per_outcome":
        unit = "USD"
        if outcome_status != "confirmed" or qualifying_outcomes is None:
            return {
                "name": objective,
                "value": None,
                "unit": unit,
                "status": outcome_status,
            }
        if qualifying_outcomes <= 0:
            return {
                "name": objective,
                "value": None,
                "unit": unit,
                "status": "unavailable",
            }
        return {
            "name": objective,
            "value": round(float(spend_usd) / float(qualifying_outcomes), 2),
            "unit": unit,
            "status": "confirmed",
        }

    if objective == "max_confirmed_outcomes":
        unit = "count"
        if outcome_status != "confirmed" or qualifying_outcomes is None:
            return {
                "name": objective,
                "value": None,
                "unit": unit,
                "status": outcome_status,
            }
        return {
            "name": objective,
            "value": int(qualifying_outcomes),
            "unit": unit,
            "status": "confirmed",
        }

    if objective == "net_value":
        unit = "USD"
        if outcome_status != "confirmed" or qualifying_outcomes is None:
            return {
                "name": objective,
                "value": None,
                "unit": unit,
                "status": outcome_status,
            }
        if outcome_value_usd is None:
            return {
                "name": objective,
                "value": None,
                "unit": unit,
                "status": "unavailable",
            }
        incentive = float(incentive_cost_usd) if incentive_cost_usd is not None else 0.0
        net_val = float(qualifying_outcomes) * (float(outcome_value_usd) - incentive) - float(
            spend_usd
        )
        return {
            "name": objective,
            "value": round(net_val, 2),
            "unit": unit,
            "status": "confirmed",
        }

    raise ValueError(f"Unsupported objective: {objective!r}")


def compute_secondary_metric(
    metric_name: str,
    numerator: int | None,
    denominator: int | None,
    operator: str,
    limit_pct: float,
    sec_status: str,
) -> dict[str, Any]:
    """Compute the secondary decision metric dict including meets_limit."""
    if sec_status in ("confirmed", "partial_window") and numerator is not None and denominator and denominator > 0:
        rate = round(100.0 * float(numerator) / float(denominator), 2)
    else:
        rate = None

    meets = evaluate_secondary_limit(rate, operator, float(limit_pct), status=sec_status)
    return {
        "name": metric_name,
        "value": rate,
        "unit": "percent",
        "status": sec_status,
        "operator": operator,
        "limit": float(limit_pct),
        "meets_limit": meets,
        "numerator": numerator,
        "denominator": denominator,
    }


def _pool_deliveries_metrics(deliveries: list[dict[str, Any]]) -> dict[str, Any]:
    """Pool spend, outcomes, and secondary counts across deliveries for one (ad_id, scope_id)."""
    total_spend = round(sum(float(d["spend_usd"]) for d in deliveries), 6)

    out_statuses = [d["target_outcome"]["status"] for d in deliveries]
    if any(s == "unavailable" for s in out_statuses):
        out_status = "unavailable"
        outcomes: int | None = None
    elif any(s == "pending" for s in out_statuses):
        out_status = "pending"
        outcomes = None
    else:
        out_status = "confirmed"
        outcomes = sum(int(d["target_outcome"]["count"]) for d in deliveries)

    sec_statuses = [d["target_secondary"]["status"] for d in deliveries]
    if any(s == "unavailable" for s in sec_statuses):
        sec_status = "unavailable"
        sec_num: int | None = None
        sec_den: int | None = None
    elif any(s == "pending" for s in sec_statuses):
        sec_status = "pending"
        sec_num = None
        sec_den = sum(
            int(d["target_secondary"]["denominator"])
            for d in deliveries
            if d["target_secondary"]["denominator"] is not None
        )
    elif any(s == "partial_window" for s in sec_statuses):
        sec_status = "partial_window"
        sec_num = sum(int(d["target_secondary"]["numerator"]) for d in deliveries)
        sec_den = sum(int(d["target_secondary"]["denominator"]) for d in deliveries)
    else:
        sec_status = "confirmed"
        sec_num = sum(int(d["target_secondary"]["numerator"]) for d in deliveries)
        sec_den = sum(int(d["target_secondary"]["denominator"]) for d in deliveries)

    return {
        "spend_usd": total_spend,
        "qualifying_outcomes": outcomes,
        "outcome_status": out_status,
        "secondary_numerator": sec_num,
        "secondary_denominator": sec_den,
        "secondary_status": sec_status,
        "delivery_ids": [d["delivery_id"] for d in deliveries],
        "outcome_report_ids": [
            d["target_outcome"]["report_id"]
            for d in deliveries
            if d["target_outcome"]["report_id"]
        ],
        "secondary_report_ids": [
            d["target_secondary"]["report_id"]
            for d in deliveries
            if d["target_secondary"]["report_id"]
        ],
    }


def build_decision_metrics(
    evidence: dict[str, Any],
    request: dict[str, Any],
    include_ineligible: bool = False,
) -> list[dict[str, Any]]:
    """Build deterministic decision metrics per (ad_id, scope_id) from retrieved evidence."""
    objective = request["objective"]
    outcome_value_usd = request.get("outcome_value_usd")
    incentive_cost_usd = request.get("incentive_cost_usd")
    sec_metric = request["secondary_metric"]
    sec_operator = request["secondary_operator"]
    sec_limit = float(request["secondary_limit_pct"])

    active_limits: dict[tuple[str, str], dict[str, Any]] = evidence.get("active_ad_limits", {})
    scopes_by_id = {s["scope_id"]: s for s in evidence.get("client_scopes", [])}

    grouped: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for d in evidence.get("deliveries", []):
        scope = scopes_by_id.get(d["scope_id"])
        if scope is None:
            continue
        if not include_ineligible and scope.get("eligible") != 1:
            continue
        grouped[(d["ad_id"], d["scope_id"])].append(d)

    results: list[dict[str, Any]] = []
    for (ad_id, scope_id), dels in sorted(grouped.items(), key=lambda kv: (kv[0][1], kv[0][0])):
        scope = scopes_by_id[scope_id]
        ad_limit = active_limits.get((scope_id, ad_id))
        pooled = _pool_deliveries_metrics(dels)

        eff_outcome_val = outcome_value_usd
        if eff_outcome_val is None and objective == "net_value":
            eff_outcome_val = extract_signed_contribution(ad_limit)

        primary = compute_primary_metric(
            objective=objective,
            spend_usd=pooled["spend_usd"],
            qualifying_outcomes=pooled["qualifying_outcomes"],
            outcome_status=pooled["outcome_status"],
            outcome_value_usd=eff_outcome_val,
            incentive_cost_usd=incentive_cost_usd,
        )
        secondary = compute_secondary_metric(
            metric_name=sec_metric,
            numerator=pooled["secondary_numerator"],
            denominator=pooled["secondary_denominator"],
            operator=sec_operator,
            limit_pct=sec_limit,
            sec_status=pooled["secondary_status"],
        )
        results.append(
            {
                "ad_variant_id": ad_id,
                "scope": {"scope_id": scope_id},
                "spend_usd": pooled["spend_usd"],
                "qualifying_outcomes": pooled["qualifying_outcomes"],
                "primary": primary,
                "secondary": secondary,
                "eligible": scope.get("eligible") == 1,
                "scope_max_spend_usd": scope.get("max_spend_usd"),
                "ad_limit": ad_limit,
                "delivery_ids": pooled["delivery_ids"],
                "outcome_report_ids": pooled["outcome_report_ids"],
                "secondary_report_ids": pooled["secondary_report_ids"],
                "effective_outcome_value_usd": eff_outcome_val,
            }
        )
    return results


def _clean_usd(value: float) -> int | float:
    rounded = round(float(value), 2)
    if abs(rounded - round(rounded)) < 1e-9:
        return int(round(rounded))
    return rounded


def _candidate_score(item: dict[str, Any], objective: str) -> tuple[float, float] | None:
    """Return a higher-is-better ranking tuple, or None if not fundable."""
    primary = item["primary"]
    secondary = item["secondary"]
    if not item.get("eligible", False):
        return None
    if primary["status"] != "confirmed" or primary["value"] is None:
        return None
    if secondary["status"] != "confirmed" or secondary["meets_limit"] is not True:
        return None

    spend = float(item["spend_usd"])
    outcomes = item["qualifying_outcomes"]
    if spend <= 0 or outcomes is None or outcomes <= 0:
        return None

    rate_per_dollar = float(outcomes) / spend

    if objective == "cost_per_outcome":
        # Lower cost_per_outcome == higher outcomes per dollar
        return (rate_per_dollar, float(outcomes))

    if objective == "max_confirmed_outcomes":
        # More expected outcomes per allocated dollar == higher outcomes per dollar
        return (rate_per_dollar, float(outcomes))

    if objective == "net_value":
        net_val = float(primary["value"])
        if net_val <= 0:
            return None
        # Expected net value per allocated dollar
        return (net_val / spend, net_val)

    return None


def solve_budget_allocation(
    decision_metrics: list[dict[str, Any]],
    evidence: dict[str, Any],
    request: dict[str, Any],
    min_confirmed_outcomes: int = 0,
    single_full_block: bool = False,
    shared_caps: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Deterministically solve optimal budget allocation under all hard limits.

    Respects:
    - request budget_usd
    - case_scopes.eligible == 1 and case_scopes.max_spend_usd
    - active ad_limits.max_spend_usd and remaining_capacity == 0
    - confirmed primary & secondary metrics with meets_limit == True
    - within-scope spillover when an ad hits its ad_limits cap before scope cap
    - optional min_confirmed_outcomes, single_full_block, and shared_caps
    """
    budget_usd = float(request["budget_usd"])
    objective = request["objective"]
    incentive = float(request["incentive_cost_usd"]) if request.get("incentive_cost_usd") is not None else 0.0

    if budget_usd <= 0:
        return {"allocations": [], "unallocated_budget_usd": _clean_usd(0.0)}

    scopes_by_id = {s["scope_id"]: s for s in evidence.get("client_scopes", [])}
    active_limits: dict[tuple[str, str], dict[str, Any]] = evidence.get("active_ad_limits", {})

    # Optional single full-block mode (used by full-budget / full-block reservation questions)
    if single_full_block:
        best_choice: tuple[float, dict[str, Any], float] | None = None
        for item in decision_metrics:
            if not item.get("eligible", False):
                continue
            sec = item["secondary"]
            if sec["status"] != "confirmed" or sec["meets_limit"] is not True:
                continue
            outcomes = item["qualifying_outcomes"]
            spend = float(item["spend_usd"])
            if outcomes is None or outcomes < max(1, min_confirmed_outcomes) or spend <= 0:
                continue

            sid = item["scope"]["scope_id"]
            aid = item["ad_variant_id"]
            scope = scopes_by_id.get(sid, {})
            ad_limit = active_limits.get((sid, aid))

            # Determine the block reservation price (cap)
            caps = [budget_usd]
            if scope.get("max_spend_usd") is not None:
                caps.append(float(scope["max_spend_usd"]))
            if ad_limit is not None:
                if ad_limit.get("remaining_capacity") == 0:
                    caps.append(0.0)
                if ad_limit.get("max_spend_usd") is not None:
                    caps.append(float(ad_limit["max_spend_usd"]))
            block_usd = min(caps)
            if block_usd <= 0:
                continue

            projected_outcomes = math.floor(block_usd * (float(outcomes) / spend))
            if objective == "net_value":
                val = item.get("effective_outcome_value_usd")
                if val is None:
                    continue
                score = projected_outcomes * (float(val) - incentive) - block_usd
                if score <= 0:
                    continue
            elif objective == "max_confirmed_outcomes":
                if projected_outcomes <= 0:
                    continue
                score = float(projected_outcomes)
            else:
                if projected_outcomes <= 0:
                    continue
                score = float(projected_outcomes) / block_usd

            if best_choice is None or score > best_choice[0]:
                best_choice = (score, item, block_usd)

        if best_choice is None:
            return {"allocations": [], "unallocated_budget_usd": _clean_usd(budget_usd)}

        _, chosen_item, block_usd = best_choice
        alloc = {
            "ad_variant_id": chosen_item["ad_variant_id"],
            "scope": {"scope_id": chosen_item["scope"]["scope_id"]},
            "allocation_usd": _clean_usd(block_usd),
        }
        return {
            "allocations": [alloc],
            "unallocated_budget_usd": _clean_usd(budget_usd - block_usd),
        }

    # Standard greedy fractional allocation with within-scope spillover
    candidates: list[tuple[tuple[float, float], dict[str, Any]]] = []
    for item in decision_metrics:
        outcomes = item.get("qualifying_outcomes")
        if outcomes is None or outcomes < min_confirmed_outcomes:
            continue
        score = _candidate_score(item, objective)
        if score is None:
            continue
        candidates.append((score, item))

    # Deterministic tie-breaking: highest score, then scope_id, then ad_variant_id
    candidates.sort(
        key=lambda x: (-x[0][0], -x[0][1], x[1]["scope"]["scope_id"], x[1]["ad_variant_id"])
    )

    remaining_budget = budget_usd
    scope_remaining: dict[str, float] = {}
    for sid, sc in scopes_by_id.items():
        if sc.get("eligible") == 1:
            scope_remaining[sid] = (
                float(sc["max_spend_usd"]) if sc.get("max_spend_usd") is not None else budget_usd
            )

    shared_cap_remaining: list[tuple[set[str], float]] = []
    if shared_caps:
        for cap in shared_caps:
            shared_cap_remaining.append((set(cap["ad_ids"]), float(cap["max_spend_usd"])))

    allocations: list[dict[str, Any]] = []
    for _, item in candidates:
        if remaining_budget <= 1e-9:
            break
        sid = item["scope"]["scope_id"]
        aid = item["ad_variant_id"]
        sc_rem = scope_remaining.get(sid, 0.0)
        if sc_rem <= 1e-9:
            continue

        ad_cap = remaining_budget
        ad_limit = active_limits.get((sid, aid))
        if ad_limit is not None:
            if ad_limit.get("remaining_capacity") == 0:
                ad_cap = 0.0
            elif ad_limit.get("max_spend_usd") is not None:
                ad_cap = min(ad_cap, float(ad_limit["max_spend_usd"]))

        for ad_set, cap_rem in shared_cap_remaining:
            if aid in ad_set:
                ad_cap = min(ad_cap, cap_rem)

        alloc_usd = min(remaining_budget, sc_rem, ad_cap)
        if alloc_usd <= 1e-9:
            continue

        allocations.append(
            {
                "ad_variant_id": aid,
                "scope": {"scope_id": sid},
                "allocation_usd": _clean_usd(alloc_usd),
            }
        )
        remaining_budget = max(0.0, remaining_budget - alloc_usd)
        scope_remaining[sid] = max(0.0, sc_rem - alloc_usd)
        for idx, (ad_set, cap_rem) in enumerate(shared_cap_remaining):
            if aid in ad_set:
                shared_cap_remaining[idx] = (ad_set, max(0.0, cap_rem - alloc_usd))

    total_allocated = sum(float(a["allocation_usd"]) for a in allocations)
    unallocated = max(0.0, budget_usd - total_allocated)
    return {
        "allocations": allocations,
        "unallocated_budget_usd": _clean_usd(unallocated),
    }
