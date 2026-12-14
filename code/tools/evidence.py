"""Strict as_of evidence retrieval across all 8 SQLite DBs and campaign briefs."""

from __future__ import annotations

from collections import defaultdict
from typing import Any

from .db import DatasetStore


def format_ms_timestamp(ms: int) -> str:
    """Format milliseconds into MM:SS or MM:SS.d (trimmed trailing zeros)."""
    total_seconds, rem_ms = divmod(int(ms), 1000)
    minutes, seconds = divmod(total_seconds, 60)
    if rem_ms == 0:
        return f"{minutes:02d}:{seconds:02d}"
    frac = f"{rem_ms:03d}".rstrip("0")
    return f"{minutes:02d}:{seconds:02d}.{frac}"


def format_segment_range(start_ms: int, end_ms: int) -> str:
    """Format a video segment millisecond range as MM:SS–MM:SS (en-dash)."""
    return f"{format_ms_timestamp(start_ms)}–{format_ms_timestamp(end_ms)}"


def _latest_by_key(
    rows: list[dict[str, Any]],
    key_fn: Any,
    order_fn: Any,
) -> dict[Any, dict[str, Any]]:
    latest: dict[Any, dict[str, Any]] = {}
    for row in rows:
        k = key_fn(row)
        prev = latest.get(k)
        if prev is None or order_fn(row) >= order_fn(prev):
            latest[k] = row
    return latest


def classify_outcome_report(
    report: dict[str, Any] | None, as_of: str
) -> dict[str, Any]:
    """Classify an outcome report as confirmed, pending, or unavailable at as_of."""
    if report is None:
        return {
            "report_id": None,
            "event": None,
            "stage": None,
            "count": None,
            "reported_on": None,
            "settles_on": None,
            "measurement_definition": None,
            "status": "unavailable",
        }

    count = report.get("count")
    settles_on = report.get("settles_on")
    if count is None or (settles_on is not None and settles_on > as_of):
        status = "pending"
        resolved_count = None
    else:
        status = "confirmed"
        resolved_count = int(count)

    return {
        "report_id": report["report_id"],
        "event": report["event"],
        "stage": report["stage"],
        "count": resolved_count,
        "reported_on": report["reported_on"],
        "settles_on": settles_on,
        "measurement_definition": report.get("measurement_definition"),
        "status": status,
    }


def classify_secondary_report(
    report: dict[str, Any] | None,
    as_of: str,
    expected_window_days: int | None = None,
) -> dict[str, Any]:
    """Classify a secondary report as confirmed, pending, partial_window, or unavailable."""
    if report is None:
        return {
            "report_id": None,
            "metric": None,
            "numerator": None,
            "denominator": None,
            "window_days": None,
            "reported_on": None,
            "settles_on": None,
            "status": "unavailable",
        }

    numerator = report.get("numerator")
    denominator = report.get("denominator")
    settles_on = report.get("settles_on")
    window_days = report.get("window_days")

    if numerator is None or (settles_on is not None and settles_on > as_of):
        status = "pending"
        resolved_num = None
    elif denominator is None or denominator == 0:
        status = "unavailable"
        resolved_num = None
    elif expected_window_days is not None and window_days is not None and window_days < expected_window_days:
        status = "partial_window"
        resolved_num = int(numerator)
    else:
        status = "confirmed"
        resolved_num = int(numerator)

    return {
        "report_id": report["report_id"],
        "metric": report["metric"],
        "numerator": resolved_num,
        "denominator": int(denominator) if denominator is not None else None,
        "window_days": int(window_days) if window_days is not None else None,
        "reported_on": report["reported_on"],
        "settles_on": settles_on,
        "status": status,
    }


def _enrich_deliveries(
    store: DatasetStore,
    deliveries: list[dict[str, Any]],
    scopes_by_id: dict[str, dict[str, Any]],
    ads_by_id: dict[str, dict[str, Any]],
    as_of: str,
    success_event: str,
    secondary_metric: str,
    expected_window_days: int | None = None,
) -> list[dict[str, Any]]:
    # Filter deliveries strictly by delivery_date <= as_of
    valid_deliveries = [d for d in deliveries if d["delivery_date"] <= as_of]
    if not valid_deliveries:
        return []

    delivery_ids = [d["delivery_id"] for d in valid_deliveries]
    outcome_rows = store.get_outcome_reports_for_deliveries(delivery_ids, as_of=as_of)
    secondary_rows = store.get_secondary_reports_for_deliveries(delivery_ids, as_of=as_of)
    video_rows = store.get_video_segments_for_deliveries(delivery_ids, as_of=as_of)

    latest_outcomes = _latest_by_key(
        outcome_rows,
        key_fn=lambda r: (r["delivery_id"], r["event"]),
        order_fn=lambda r: (r["reported_on"], r["report_id"]),
    )
    latest_secondaries = _latest_by_key(
        secondary_rows,
        key_fn=lambda r: (r["delivery_id"], r["metric"]),
        order_fn=lambda r: (r["reported_on"], r["report_id"]),
    )

    outcomes_by_delivery: dict[str, dict[str, dict[str, Any]]] = defaultdict(dict)
    for (did, event), row in latest_outcomes.items():
        outcomes_by_delivery[did][event] = classify_outcome_report(row, as_of)

    secondaries_by_delivery: dict[str, dict[str, dict[str, Any]]] = defaultdict(dict)
    for (did, metric), row in latest_secondaries.items():
        exp_w = expected_window_days if metric == secondary_metric else None
        secondaries_by_delivery[did][metric] = classify_secondary_report(
            row, as_of, expected_window_days=exp_w
        )

    videos_by_delivery: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for v in video_rows:
        enriched_v = dict(v)
        enriched_v["timestamp_range"] = format_segment_range(
            v["segment_start_ms"], v["segment_end_ms"]
        )
        start_pb = v["playbacks_at_start"]
        end_pb = v["playbacks_at_end"]
        enriched_v["retention_pct"] = (
            round(100.0 * end_pb / start_pb, 2) if start_pb and start_pb > 0 else None
        )
        videos_by_delivery[v["delivery_id"]].append(enriched_v)

    enriched: list[dict[str, Any]] = []
    for d in valid_deliveries:
        did = d["delivery_id"]
        target_outcome = outcomes_by_delivery[did].get(
            success_event, classify_outcome_report(None, as_of)
        )
        target_secondary = secondaries_by_delivery[did].get(
            secondary_metric,
            classify_secondary_report(None, as_of, expected_window_days=expected_window_days),
        )
        enriched.append(
            {
                **d,
                "ad": ads_by_id.get(d["ad_id"]),
                "scope": scopes_by_id.get(d["scope_id"]),
                "outcome_reports": dict(outcomes_by_delivery[did]),
                "secondary_reports": dict(secondaries_by_delivery[did]),
                "target_outcome": target_outcome,
                "target_secondary": target_secondary,
                "video_segments": videos_by_delivery.get(did, []),
            }
        )
    return enriched


def _pool_ab_tests(
    ab_rows: list[dict[str, Any]],
    deliveries_by_id: dict[str, dict[str, Any]],
) -> list[dict[str, Any]]:
    by_comp: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in ab_rows:
        by_comp[row["comparison_id"]].append(row)

    comparisons: list[dict[str, Any]] = []
    for comp_id in sorted(by_comp):
        rows = by_comp[comp_id]
        by_arm: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for row in rows:
            by_arm[row["arm_id"]].append(row)

        arms_out: list[dict[str, Any]] = []
        for arm_id in sorted(by_arm):
            arm_rows = by_arm[arm_id]
            arm_dids = [r["delivery_id"] for r in arm_rows]
            arm_dels = [deliveries_by_id[did] for did in arm_dids if did in deliveries_by_id]

            total_spend = round(sum(float(d["spend_usd"]) for d in arm_dels), 6)
            total_impr = sum(int(d["impressions"]) for d in arm_dels)
            total_clicks = sum(int(d["clicks"]) for d in arm_dels)

            # Pool target outcomes across deliveries in arm
            out_statuses = [d["target_outcome"]["status"] for d in arm_dels]
            if not arm_dels or any(s == "unavailable" for s in out_statuses):
                pooled_out_status = "unavailable"
                pooled_outcomes: int | None = None
            elif any(s == "pending" for s in out_statuses):
                pooled_out_status = "pending"
                pooled_outcomes = None
            else:
                pooled_out_status = "confirmed"
                pooled_outcomes = sum(int(d["target_outcome"]["count"]) for d in arm_dels)

            # Pool target secondary across deliveries in arm
            sec_statuses = [d["target_secondary"]["status"] for d in arm_dels]
            if not arm_dels or any(s == "unavailable" for s in sec_statuses):
                pooled_sec_status = "unavailable"
                pooled_sec_num: int | None = None
                pooled_sec_den: int | None = None
            elif any(s == "pending" for s in sec_statuses):
                pooled_sec_status = "pending"
                pooled_sec_num = None
                pooled_sec_den = sum(
                    int(d["target_secondary"]["denominator"])
                    for d in arm_dels
                    if d["target_secondary"]["denominator"] is not None
                )
            elif any(s == "partial_window" for s in sec_statuses):
                pooled_sec_status = "partial_window"
                pooled_sec_num = sum(int(d["target_secondary"]["numerator"]) for d in arm_dels)
                pooled_sec_den = sum(int(d["target_secondary"]["denominator"]) for d in arm_dels)
            else:
                pooled_sec_status = "confirmed"
                pooled_sec_num = sum(int(d["target_secondary"]["numerator"]) for d in arm_dels)
                pooled_sec_den = sum(int(d["target_secondary"]["denominator"]) for d in arm_dels)

            ad_ids = sorted({d["ad_id"] for d in arm_dels})
            scope_ids = sorted({d["scope_id"] for d in arm_dels})
            outcome_report_ids = [
                d["target_outcome"]["report_id"]
                for d in arm_dels
                if d["target_outcome"]["report_id"]
            ]
            secondary_report_ids = [
                d["target_secondary"]["report_id"]
                for d in arm_dels
                if d["target_secondary"]["report_id"]
            ]

            arms_out.append(
                {
                    "arm_id": arm_id,
                    "delivery_ids": arm_dids,
                    "ad_ids": ad_ids,
                    "scope_ids": scope_ids,
                    "assignment_method": arm_rows[0]["assignment_method"],
                    "changed_element": arm_rows[0]["changed_element"],
                    "held_fixed": arm_rows[0]["held_fixed"],
                    "reported_on": max(r["reported_on"] for r in arm_rows),
                    "spend_usd": total_spend,
                    "impressions": total_impr,
                    "clicks": total_clicks,
                    "qualifying_outcomes": pooled_outcomes,
                    "outcome_status": pooled_out_status,
                    "secondary_numerator": pooled_sec_num,
                    "secondary_denominator": pooled_sec_den,
                    "secondary_status": pooled_sec_status,
                    "outcome_report_ids": outcome_report_ids,
                    "secondary_report_ids": secondary_report_ids,
                }
            )

        comparisons.append(
            {
                "comparison_id": comp_id,
                "reported_on": max(r["reported_on"] for r in rows),
                "arms": arms_out,
            }
        )
    return comparisons


def retrieve_case_evidence(
    store: DatasetStore,
    request: dict[str, Any],
    expected_window_days: int | None = None,
) -> dict[str, Any]:
    """Retrieve all strictly as_of-filtered evidence for a marketing request."""
    case_id = request["case_id"]
    campaign_id = request["campaign_id"]
    as_of = request["as_of"]
    success_event = request["success_event"]
    secondary_metric = request["secondary_metric"]

    campaign_brief = store.get_campaign_brief(campaign_id)

    # 1. Client scopes (eligible vs ineligible)
    client_scopes = store.get_case_scopes(case_id)
    eligible_scopes = [s for s in client_scopes if s["eligible"] == 1]
    ineligible_scopes = [s for s in client_scopes if s["eligible"] == 0]
    client_scopes_by_id = {s["scope_id"]: s for s in client_scopes}
    client_scope_ids = [s["scope_id"] for s in client_scopes]

    # 2. Campaign & peer ads
    all_campaign_ads = store.get_ads_for_campaign(campaign_id)
    campaign_ads = [a for a in all_campaign_ads if a["ad_source"] == "campaign"]
    peer_ads = [a for a in all_campaign_ads if a["ad_source"] == "peer"]
    ads_by_id = {a["ad_id"]: a for a in all_campaign_ads}

    # 3. Active & future ad_limits (strict reported_on <= as_of)
    all_visible_limits = store.get_ad_limits_for_scopes(
        client_scope_ids, as_of=as_of, effective_only=False
    )
    active_limit_rows = [l for l in all_visible_limits if l["effective_on"] <= as_of]
    future_limit_rows = [l for l in all_visible_limits if l["effective_on"] > as_of]
    active_ad_limits = _latest_by_key(
        active_limit_rows,
        key_fn=lambda r: (r["scope_id"], r["ad_id"]),
        order_fn=lambda r: (r["effective_on"], r["reported_on"], r["limit_id"]),
    )

    # 4. Client deliveries (and any missing ad metadata)
    raw_client_deliveries = store.get_deliveries_for_scopes(client_scope_ids)
    missing_ad_ids = [
        d["ad_id"] for d in raw_client_deliveries if d["ad_id"] not in ads_by_id
    ]
    if missing_ad_ids:
        ads_by_id.update(store.get_ads_by_ids(missing_ad_ids))

    client_deliveries = _enrich_deliveries(
        store=store,
        deliveries=raw_client_deliveries,
        scopes_by_id=client_scopes_by_id,
        ads_by_id=ads_by_id,
        as_of=as_of,
        success_event=success_event,
        secondary_metric=secondary_metric,
        expected_window_days=expected_window_days,
    )
    deliveries_by_id = {d["delivery_id"]: d for d in client_deliveries}

    # 5. Peer deliveries & peer scopes
    peer_ad_ids = [a["ad_id"] for a in peer_ads]
    raw_peer_deliveries = store.get_deliveries_for_ads(peer_ad_ids)
    peer_scope_ids = sorted({d["scope_id"] for d in raw_peer_deliveries})
    peer_scopes_by_id = store.get_scopes_by_ids(peer_scope_ids)
    peer_deliveries = _enrich_deliveries(
        store=store,
        deliveries=raw_peer_deliveries,
        scopes_by_id=peer_scopes_by_id,
        ads_by_id=ads_by_id,
        as_of=as_of,
        success_event=success_event,
        secondary_metric=secondary_metric,
        expected_window_days=expected_window_days,
    )
    for pd in peer_deliveries:
        deliveries_by_id[pd["delivery_id"]] = pd

    # 6. Completed A/B tests (reported_on <= as_of) touching client deliveries
    client_delivery_ids = [d["delivery_id"] for d in client_deliveries]
    ab_rows = store.get_ab_tests_for_deliveries(client_delivery_ids, as_of=as_of)

    # Fetch any A/B arm deliveries that weren't in client_deliveries (defensive)
    extra_ab_dids = [
        r["delivery_id"] for r in ab_rows if r["delivery_id"] not in deliveries_by_id
    ]
    if extra_ab_dids:
        extra_raw = list(store.get_deliveries_by_ids(extra_ab_dids).values())
        extra_sids = sorted({d["scope_id"] for d in extra_raw if d["scope_id"] not in client_scopes_by_id})
        extra_scopes = dict(client_scopes_by_id)
        if extra_sids:
            extra_scopes.update(store.get_scopes_by_ids(extra_sids))
        extra_aids = [d["ad_id"] for d in extra_raw if d["ad_id"] not in ads_by_id]
        if extra_aids:
            ads_by_id.update(store.get_ads_by_ids(extra_aids))
        for ed in _enrich_deliveries(
            store=store,
            deliveries=extra_raw,
            scopes_by_id=extra_scopes,
            ads_by_id=ads_by_id,
            as_of=as_of,
            success_event=success_event,
            secondary_metric=secondary_metric,
            expected_window_days=expected_window_days,
        ):
            deliveries_by_id[ed["delivery_id"]] = ed

    ab_tests = _pool_ab_tests(ab_rows, deliveries_by_id)

    return {
        "case_id": case_id,
        "campaign_id": campaign_id,
        "as_of": as_of,
        "campaign_brief": campaign_brief,
        "client_scopes": client_scopes,
        "eligible_scopes": eligible_scopes,
        "ineligible_scopes": ineligible_scopes,
        "campaign_ads": campaign_ads,
        "peer_ads": peer_ads,
        "peer_scopes": list(peer_scopes_by_id.values()),
        "active_ad_limits": active_ad_limits,
        "future_ad_limits": future_limit_rows,
        "deliveries": client_deliveries,
        "peer_deliveries": peer_deliveries,
        "ab_tests": ab_tests,
    }
