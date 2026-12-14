"""Deterministic verification & guard checks for candidate campaign plans."""

from __future__ import annotations

import math
import re
from collections import defaultdict
from typing import Any

VALID_STATUSES = {"confirmed", "pending", "unavailable", "partial_window", "projected"}

BANNED_PLACEHOLDER_PHRASES = (
    "current control creative",
    "proposed test variant",
    "single isolated creative element",
    "current control",
    "control creative",
    "control variant",
    "generic variant",
    "test variant",
    "new variant",
)

_BARE_PLACEHOLDER_RE = re.compile(
    r"^\s*(?:variant\s*[ab12]|arm\s*[ab12]|control|treatment|current\s+creative|creative\s+variant)\s*$",
    re.IGNORECASE,
)


def is_placeholder_text(text: str) -> bool:
    """Return True if text is a generic banned placeholder arm/varied label."""
    low = (text or "").strip().lower()
    if not low:
        return True
    if _BARE_PLACEHOLDER_RE.match(low):
        return True
    return any(phrase in low for phrase in BANNED_PLACEHOLDER_PHRASES)


def _is_num(x: Any) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool) and not math.isnan(x) and not math.isinf(x)


def _close(a: float, b: float, abs_tol: float = 0.05, rel_tol: float = 0.01) -> bool:
    return math.isclose(a, b, rel_tol=rel_tol, abs_tol=abs_tol)


def collect_valid_source_ids(evidence: dict[str, Any], request: dict[str, Any]) -> set[str]:
    """Build the set of all cutoff-safe source_ids observed in the case's retrieved evidence."""
    valid: set[str] = {request["case_id"], request["campaign_id"]}
    brief = evidence.get("campaign_brief")
    if brief:
        if brief.get("filename"):
            valid.add(brief["filename"])
            valid.add(f"campaign_briefs/{brief['filename']}")
            valid.add(brief["filename"].removesuffix(".md"))
    for s in evidence.get("client_scopes", []) + evidence.get("peer_scopes", []):
        valid.add(s["scope_id"])
    for a in evidence.get("campaign_ads", []) + evidence.get("peer_ads", []):
        valid.add(a["ad_id"])
        for mp in a.get("media_paths") or []:
            valid.add(mp)
    for lim in evidence.get("active_ad_limits", {}).values():
        valid.add(lim["limit_id"])
    for lim in evidence.get("future_ad_limits", []):
        valid.add(lim["limit_id"])
    for d in evidence.get("deliveries", []) + evidence.get("peer_deliveries", []):
        valid.add(d["delivery_id"])
        for rep in (d.get("outcome_reports") or {}).values():
            if rep.get("report_id"):
                valid.add(rep["report_id"])
        for rep in (d.get("secondary_reports") or {}).values():
            if rep.get("report_id"):
                valid.add(rep["report_id"])
        for seg in d.get("video_segments") or []:
            if seg.get("segment_report_id"):
                valid.add(seg["segment_report_id"])
    for ab in evidence.get("ab_tests", []):
        valid.add(ab["comparison_id"])
    return valid


def validate_plan(
    plan: dict[str, Any],
    evidence: dict[str, Any],
    request: dict[str, Any],
    baseline_dm: list[dict[str, Any]],
    constraints: dict[str, Any],
) -> tuple[bool, list[str]]:
    """Validate a candidate plan dict against all hard contract, cutoff, metric, and limit rules."""
    errors: list[str] = []
    budget_usd = float(request["budget_usd"])
    objective = request["objective"]
    sec_op = request["secondary_operator"]
    sec_limit = float(request["secondary_limit_pct"])

    # 1. Required top-level containers
    for key in (
        "allocations",
        "decision_metrics",
        "creative_recommendations",
        "comparisons",
        "evidence_refs",
    ):
        val = plan.get(key)
        if not isinstance(val, list) or not all(isinstance(item, dict) for item in val):
            errors.append(f"Field '{key}' must be a JSON array of objects.")

    unalloc = plan.get("unallocated_budget_usd")
    if not _is_num(unalloc) or float(unalloc) < -1e-6:
        errors.append(f"Invalid unallocated_budget_usd={unalloc!r}.")
        unalloc_f = 0.0
    else:
        unalloc_f = float(unalloc)

    rationale = (plan.get("rationale") or "").strip() if isinstance(plan.get("rationale"), str) else ""
    if not rationale:
        errors.append("rationale must be a non-empty string.")

    if errors:
        return False, errors

    allocs: list[dict[str, Any]] = plan["allocations"]
    dms: list[dict[str, Any]] = plan["decision_metrics"]
    crs: list[dict[str, Any]] = plan["creative_recommendations"]
    cmps: list[dict[str, Any]] = plan["comparisons"]
    refs: list[dict[str, Any]] = plan["evidence_refs"]

    scopes_by_id = {s["scope_id"]: s for s in evidence.get("client_scopes", [])}
    peer_ad_ids = {a["ad_id"] for a in evidence.get("peer_ads", [])}
    active_limits = evidence.get("active_ad_limits", {})
    dm_baseline_map = {(m["scope"]["scope_id"], m["ad_variant_id"]): m for m in baseline_dm}
    valid_source_ids = collect_valid_source_ids(evidence, request)

    # 2. Allocations & budget conservation
    total_alloc = 0.0
    spend_by_scope: dict[str, float] = defaultdict(float)
    spend_by_scope_ad: dict[tuple[str, str], float] = defaultdict(float)
    spend_by_ad: dict[str, float] = defaultdict(float)

    for idx, a in enumerate(allocs):
        aid = a.get("ad_variant_id")
        scope_obj = a.get("scope")
        sid = scope_obj.get("scope_id") if isinstance(scope_obj, dict) else None
        amt = a.get("allocation_usd")
        if not aid or not isinstance(aid, str):
            errors.append(f"allocations[{idx}] missing valid ad_variant_id.")
            continue
        if aid in peer_ad_ids:
            errors.append(f"allocations[{idx}] cannot allocate to peer ad {aid}.")
            continue
        if not sid or sid not in scopes_by_id:
            errors.append(f"allocations[{idx}] scope {sid!r} is not a client scope for {request['case_id']}.")
            continue
        if scopes_by_id[sid].get("eligible") != 1:
            errors.append(f"allocations[{idx}] scope {sid} is ineligible (eligible=0).")
            continue
        if not _is_num(amt) or float(amt) < 0:
            errors.append(f"allocations[{idx}] invalid allocation_usd={amt!r}.")
            continue
        amt_f = float(amt)
        total_alloc += amt_f
        spend_by_scope[sid] += amt_f
        spend_by_scope_ad[(sid, aid)] += amt_f
        spend_by_ad[aid] += amt_f

        if amt_f > 0:
            base = dm_baseline_map.get((sid, aid))
            if base is None:
                errors.append(f"allocations[{idx}] ({aid},{sid}) has no cutoff-valid delivery evidence.")
            else:
                if base["primary"]["status"] != "confirmed":
                    errors.append(
                        f"allocations[{idx}] ({aid},{sid}) primary status is {base['primary']['status']!r}, not confirmed."
                    )
                if base["secondary"]["status"] != "confirmed" or base["secondary"]["meets_limit"] is not True:
                    errors.append(
                        f"allocations[{idx}] ({aid},{sid}) fails or has unconfirmed secondary limit."
                    )
                if (
                    objective == "net_value"
                    and base["primary"]["value"] is not None
                    and float(base["primary"]["value"]) <= 0
                ):
                    errors.append(f"allocations[{idx}] ({aid},{sid}) has non-positive net_value ({base['primary']['value']}).")
                min_req = int(constraints.get("min_confirmed_outcomes") or 0)
                if min_req > 0:
                    q_out = base.get("qualifying_outcomes")
                    if q_out is None or int(q_out) < min_req:
                        errors.append(
                            f"allocations[{idx}] ({aid},{sid}) has {q_out} confirmed outcomes < required min {min_req}."
                        )

    if not _close(total_alloc + unalloc_f, budget_usd, abs_tol=0.02, rel_tol=1e-5):
        errors.append(
            f"Budget mismatch: sum(allocations)={total_alloc:.2f} + unallocated={unalloc_f:.2f} != budget={budget_usd:.2f}."
        )

    for sid, sp in spend_by_scope.items():
        cap = scopes_by_id[sid].get("max_spend_usd")
        if cap is not None and sp > float(cap) + 0.02:
            errors.append(f"Scope {sid} spend ${sp:.2f} exceeds max_spend_usd=${float(cap):.2f}.")

    for (sid, aid), sp in spend_by_scope_ad.items():
        lim = active_limits.get((sid, aid))
        if lim is not None:
            if lim.get("remaining_capacity") is not None and int(lim["remaining_capacity"]) <= 0 and sp > 0.01:
                errors.append(f"({aid},{sid}) spend ${sp:.2f} violates remaining_capacity=0.")
            if lim.get("max_spend_usd") is not None and sp > float(lim["max_spend_usd"]) + 0.02:
                errors.append(
                    f"({aid},{sid}) spend ${sp:.2f} exceeds ad_limit max_spend_usd=${float(lim['max_spend_usd']):.2f}."
                )

    for cap in constraints.get("shared_caps") or []:
        cap_ads = set(cap["ad_ids"])
        cap_amt = float(cap["max_spend_usd"])
        combined = sum(spend_by_ad.get(a, 0.0) for a in cap_ads)
        if combined > cap_amt + 0.02:
            errors.append(
                f"Shared cap for {sorted(cap_ads)} exceeded: ${combined:.2f} > ${cap_amt:.2f}."
            )

    if constraints.get("single_full_block") and len([a for a in allocs if float(a.get("allocation_usd") or 0) > 0]) > 1:
        errors.append("Question requires at most one full-block reservation, but multiple placements were funded.")

    # 3. Decision metrics checks
    for idx, dm in enumerate(dms):
        aid = dm.get("ad_variant_id")
        scope_obj = dm.get("scope")
        sid = scope_obj.get("scope_id") if isinstance(scope_obj, dict) else None
        prim = dm.get("primary")
        sec = dm.get("secondary")
        if not isinstance(prim, dict) or not isinstance(sec, dict):
            errors.append(f"decision_metrics[{idx}] missing primary or secondary object.")
            continue
        p_st = prim.get("status")
        s_st = sec.get("status")
        if p_st not in VALID_STATUSES or s_st not in VALID_STATUSES:
            errors.append(f"decision_metrics[{idx}] invalid status ({p_st!r}, {s_st!r}).")
            continue
        if p_st in ("pending", "unavailable") and prim.get("value") is not None:
            errors.append(f"decision_metrics[{idx}] primary status={p_st} must have value=null.")
        if s_st in ("pending", "unavailable") and (sec.get("value") is not None or sec.get("meets_limit") is not None):
            errors.append(f"decision_metrics[{idx}] secondary status={s_st} must have value=null and meets_limit=null.")
        if sec.get("operator") != sec_op:
            errors.append(f"decision_metrics[{idx}] secondary operator={sec.get('operator')!r} != {sec_op!r}.")
        if not _is_num(sec.get("limit")) or not _close(float(sec["limit"]), sec_limit, abs_tol=1e-4, rel_tol=1e-4):
            errors.append(f"decision_metrics[{idx}] secondary limit={sec.get('limit')!r} != {sec_limit}.")

        base = dm_baseline_map.get((sid, aid))
        if base is not None:
            if p_st not in ("partial_window", "projected") and p_st != base["primary"]["status"]:
                errors.append(
                    f"decision_metrics[{idx}] ({aid},{sid}) primary status={p_st!r} != {base['primary']['status']!r}."
                )
            if (
                p_st == "confirmed"
                and base["primary"]["value"] is not None
                and _is_num(prim.get("value"))
                and not _close(float(prim["value"]), float(base["primary"]["value"]), abs_tol=0.06, rel_tol=0.015)
            ):
                errors.append(
                    f"decision_metrics[{idx}] ({aid},{sid}) primary value={prim['value']} != {base['primary']['value']}."
                )
            if s_st not in ("partial_window", "projected") and s_st != base["secondary"]["status"]:
                errors.append(
                    f"decision_metrics[{idx}] ({aid},{sid}) secondary status={s_st!r} != {base['secondary']['status']!r}."
                )
            if s_st == "confirmed" and sec.get("meets_limit") != base["secondary"]["meets_limit"]:
                errors.append(
                    f"decision_metrics[{idx}] ({aid},{sid}) meets_limit={sec.get('meets_limit')} != {base['secondary']['meets_limit']}."
                )

    # 4. Comparisons checks
    ab_by_id = {ab["comparison_id"]: ab for ab in evidence.get("ab_tests", [])}
    for idx, cp in enumerate(cmps):
        st = cp.get("status")
        if st not in ("analyzed", "proposed"):
            errors.append(f"comparisons[{idx}] invalid status={st!r}.")
            continue
        for lf in ("arms", "varied", "held_fixed"):
            lv = cp.get(lf)
            if not isinstance(lv, list) or not lv or not all(isinstance(x, str) and x.strip() for x in lv):
                errors.append(f"comparisons[{idx}].{lf} must be a non-empty list of strings.")
        if st == "analyzed":
            cid = cp.get("comparison_id")
            if cid not in ab_by_id:
                errors.append(f"comparisons[{idx}] unknown or post-cutoff comparison_id={cid!r}.")
            else:
                valid_arms = {a["arm_id"] for a in (ab_by_id[cid].get("arms") or [])}
                for arm in cp.get("arms") or []:
                    if arm not in valid_arms and not any(va in arm for va in valid_arms):
                        errors.append(
                            f"comparisons[{idx}] arm={arm!r} not in {sorted(valid_arms)} for {cid}."
                        )
            if not (isinstance(cp.get("finding"), str) and cp["finding"].strip()):
                errors.append(f"comparisons[{idx}] analyzed comparison missing finding.")
        else:
            if cp.get("comparison_id") is not None:
                errors.append(f"comparisons[{idx}] proposed test must have comparison_id=null.")
            if not (isinstance(cp.get("decision_rule"), str) and cp["decision_rule"].strip()):
                errors.append(f"comparisons[{idx}] proposed test missing decision_rule.")
            for arm in cp.get("arms") or []:
                if is_placeholder_text(arm):
                    errors.append(
                        f"comparisons[{idx}] proposed arm={arm!r} is a generic placeholder; "
                        "name a concrete ad_id, copy/CTA quote, visual detail, or timestamp."
                    )
            for v_item in cp.get("varied") or []:
                if is_placeholder_text(v_item):
                    errors.append(
                        f"comparisons[{idx}] proposed varied={v_item!r} is a generic placeholder; "
                        "name the exact isolated creative/copy/visual/timestamp change."
                    )
            avail = cp.get("available_for_test_usd")
            if avail is not None and (not _is_num(avail) or not _close(float(avail), unalloc_f, abs_tol=0.05, rel_tol=0.01)):
                errors.append(
                    f"comparisons[{idx}] available_for_test_usd={avail} != unallocated_budget_usd={unalloc_f}."
                )
            est = cp.get("estimated_cost_usd")
            fits = cp.get("fits_budget")
            if fits is not None and not isinstance(fits, bool):
                errors.append(f"comparisons[{idx}] fits_budget must be boolean, got {fits!r}.")
            fits_dl = cp.get("fits_deadline")
            if fits_dl is not None and not isinstance(fits_dl, bool):
                errors.append(f"comparisons[{idx}] fits_deadline must be boolean, got {fits_dl!r}.")
            if est is not None and avail is not None and isinstance(fits, bool):
                if fits != (float(est) <= float(avail) + 1e-6):
                    errors.append(f"comparisons[{idx}] fits_budget={fits} inconsistent with cost={est} vs avail={avail}.")

    # Ensure every completed ab_test in evidence is reported as analyzed
    analyzed_ids = {cp.get("comparison_id") for cp in cmps if cp.get("status") == "analyzed"}
    for req_ab_id in ab_by_id:
        if req_ab_id not in analyzed_ids:
            errors.append(f"Completed A/B test {req_ab_id} (reported <= as_of) is missing from comparisons.")

    # 5. Creative recommendations checks
    seg_by_id = {
        s["segment_report_id"]: s
        for s in evidence.get("video_segments", [])
        if s.get("segment_report_id")
    }
    for idx, cr in enumerate(crs):
        if not (isinstance(cr.get("element"), str) and cr["element"].strip()):
            errors.append(f"creative_recommendations[{idx}] missing element.")
        if not (isinstance(cr.get("proposed_change"), str) and cr["proposed_change"].strip()):
            errors.append(f"creative_recommendations[{idx}] missing proposed_change.")
        src = cr.get("source_id")
        if src is not None and src not in valid_source_ids:
            errors.append(f"creative_recommendations[{idx}] unknown or post-cutoff source_id={src!r}.")
        elif src in seg_by_id:
            ref_txt = str(cr.get("reference") or "")
            expected_ts = seg_by_id[src].get("timestamp_range", "")
            if expected_ts and re.search(r"\d{1,2}:\d{1,2}", ref_txt) and expected_ts not in ref_txt:
                errors.append(
                    f"creative_recommendations[{idx}] reference={ref_txt!r} must include exact timestamp {expected_ts!r} from {src}."
                )

    # 6. Evidence refs checks
    if not refs:
        errors.append("evidence_refs must not be empty.")
    cited_sids: set[str] = set()
    for idx, rf in enumerate(refs):
        sid = rf.get("source_id")
        if not sid or not isinstance(sid, str) or sid not in valid_source_ids:
            errors.append(f"evidence_refs[{idx}] unknown or post-cutoff source_id={sid!r}.")
        else:
            cited_sids.add(sid)

    # Ensure case_id or campaign_id/brief is cited
    brief_names: set[str] = {request["case_id"], request["campaign_id"]}
    brief = evidence.get("campaign_brief")
    if brief and brief.get("filename"):
        brief_names.add(brief["filename"])
        brief_names.add(f"campaign_briefs/{brief['filename']}")
        brief_names.add(brief["filename"].removesuffix(".md"))
    if cited_sids and not (cited_sids & brief_names):
        errors.append(
            f"evidence_refs must cite {request['case_id']} or the campaign brief ({request['campaign_id']})."
        )

    # Ensure every funded (ad_id, scope_id) has supporting evidence cited
    for a in allocs:
        if float(a.get("allocation_usd") or 0) <= 0:
            continue
        aid = a["ad_variant_id"]
        sid = a["scope"]["scope_id"]
        base = dm_baseline_map.get((sid, aid))
        if base is not None:
            supporting = (
                {aid, sid}
                | set(base.get("delivery_ids") or [])
                | set(base.get("outcome_report_ids") or [])
                | set(base.get("secondary_report_ids") or [])
            )
            if not (cited_sids & supporting):
                errors.append(
                    f"Funded placement ({aid},{sid}) has no supporting delivery/report/scope cited in evidence_refs."
                )

    return (len(errors) == 0), errors
