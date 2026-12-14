"""Hybrid Deterministic + LLM Campaign Budget Review Agent Pipeline."""

from __future__ import annotations

import json
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

from tools.db import DatasetStore
from tools.evidence import retrieve_case_evidence
from tools.metrics import (
    build_decision_metrics,
    compute_primary_metric,
    compute_secondary_metric,
    solve_budget_allocation,
)

from .constraints import parse_question_constraints
from .creative import CreativeCatalog
from .guard import collect_valid_source_ids, is_placeholder_text, validate_plan
from .llm import LLMClient

_SYSTEM_PROMPT = """You are a senior marketing analytics and campaign budget review agent.
Given strictly as_of-filtered evidence, deterministic metric calculations, the FROZEN deterministic
budget allocation, cached multimodal creative summaries (headline, body_copy, cta, on_screen_text,
visual_elements, video_segments), peer creatives, and the client's question, return a single JSON
object with keys:
- "allocations": echo deterministic_baseline_plan.allocations unchanged (money path is frozen)
- "unallocated_budget_usd": echo deterministic_baseline_plan.unallocated_budget_usd unchanged
- "decision_metrics": echo deterministic_decision_metrics unchanged
- "creative_recommendations": array of objects with ad_variant_id (or null for a new brief), element, proposed_change, and optional reference (exact MM:SS–MM:SS timestamp, quoted copy/CTA, or image visual/on-screen text), reason, source_id
- "comparisons": array of analyzed and/or proposed A/B comparison objects. EVERY object MUST include "status" ("analyzed" or "proposed"), "arms", "varied", and "held_fixed" (lists of strings).
  * For every item in ab_tests_cutoff_filtered, you MUST include a "status": "analyzed" entry with exact comparison_id, exact arm_ids, and a numeric "finding".
  * Whenever the question asks what to test, compare, sketch, borrow, or validate next (or mentions an experiment/test slot), include a "status": "proposed" entry with "comparison_id": null, concrete arms, concrete varied/held_fixed, "decision_rule", and (when test pricing/timing is stated) "estimated_cost_usd", "available_for_test_usd" (equal to unallocated_budget_usd), "fits_budget", and "fits_deadline".
- "evidence_refs": array of {"source_id": str, "detail": str} using ONLY source_ids present in valid_source_ids (cite the case_id, campaign brief, funded deliveries, outcome/secondary reports, active ad limits, ab_tests, video segments, and any referenced peer ads)
- "rationale": concise 2-6 sentence explanation of how the plan fits the client's goal, budget, secondary limit, creative/peer/test findings, and — whenever any candidate has pending/unavailable metrics — an explicit "What would change the plan:" conditional sentence.

HARD RULES:
1. NEVER use generic placeholder arms or varied labels ("current control", "current control creative", "proposed test variant", "single isolated creative element", "variant A/B"). Every arm MUST name a concrete ad_id, exact copy/CTA quote, on-screen text/visual detail from creative_summaries, or MM:SS–MM:SS timestamp.
2. Never cite or use evidence after as_of. Never cite source_ids outside valid_source_ids.
3. When peer ads are relevant to the question, cite the peer ad_id, quote the exact peer creative detail, and state whether peer audience/window comparability holds.
4. Keep JSON compact and valid. Return ONLY the JSON object."""


def _clean_usd(value: float) -> int | float:
    rounded = round(float(value), 2)
    if abs(rounded - round(rounded)) < 1e-9:
        return int(round(rounded))
    return rounded


def _split_list_text(text: str | None, fallback: str) -> list[str]:
    if not text or not str(text).strip():
        return [fallback]
    parts = [p.strip() for p in re.split(r"[,;]+", str(text)) if p.strip()]
    return parts if parts else [fallback]


def _format_dm_for_output(dm_list: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Strip internal helper keys and emit clean output_json.md-compliant decision_metrics."""
    out: list[dict[str, Any]] = []
    for item in dm_list:
        sec = item["secondary"]
        out.append(
            {
                "ad_variant_id": item["ad_variant_id"],
                "scope": {"scope_id": item["scope"]["scope_id"]},
                "spend_usd": item["spend_usd"],
                "qualifying_outcomes": item["qualifying_outcomes"],
                "primary": dict(item["primary"]),
                "secondary": {
                    "name": sec["name"],
                    "value": sec["value"],
                    "unit": sec["unit"],
                    "status": sec["status"],
                    "operator": sec["operator"],
                    "limit": sec["limit"],
                    "meets_limit": sec["meets_limit"],
                },
            }
        )
    return out


def _format_ms_tenth(ms: int) -> str:
    sec = float(ms) / 1000.0
    mins = int(sec // 60)
    rem = sec - mins * 60
    if abs(rem - round(rem)) < 1e-6:
        return f"{mins:02d}:{int(round(rem)):02d}"
    return f"{mins:02d}:{rem:04.1f}"


def _format_seg_range(start_ms: int, end_ms: int) -> str:
    return f"{_format_ms_tenth(start_ms)}–{_format_ms_tenth(end_ms)}"


def _find_best_video_segment(evidence: dict[str, Any]) -> dict[str, Any] | None:
    """Return the most informative video segment (preferring late/demo or highest retention)."""
    best: dict[str, Any] | None = None
    for d in evidence.get("deliveries", []):
        for seg in d.get("video_segments") or []:
            cand = {
                **seg,
                "ad_id": d["ad_id"],
                "delivery_id": d["delivery_id"],
                "timestamp_range": _format_seg_range(
                    int(seg["segment_start_ms"]), int(seg["segment_end_ms"])
                ),
            }
            if best is None:
                best = cand
            else:
                cand_score = (1 if cand["segment_start_ms"] > 0 else 0, cand.get("retention_pct") or 0.0)
                best_score = (1 if best["segment_start_ms"] > 0 else 0, best.get("retention_pct") or 0.0)
                if cand_score > best_score:
                    best = cand
    return best


def _short_snippet(text: str | None, max_len: int = 58) -> str:
    if not text:
        return ""
    clean = " ".join(str(text).split()).strip()
    if len(clean) <= max_len:
        return clean
    return clean[: max_len - 1].rstrip() + "…"


def _extract_ad_visual_detail(ad_summary: dict[str, Any] | None) -> tuple[str | None, str | None]:
    """Return (on_screen_text_snippet, visual_element_snippet) from cached creative_catalog."""
    if not ad_summary:
        return None, None
    for md in ad_summary.get("media_descriptions") or []:
        ost = [s for s in (md.get("on_screen_text") or []) if isinstance(s, str) and s.strip()]
        vis = [s for s in (md.get("visual_elements") or []) if isinstance(s, str) and s.strip()]
        if ost or vis:
            return (
                _short_snippet(ost[0], 50) if ost else None,
                _short_snippet(vis[0], 50) if vis else None,
            )
    return None, None


def _pick_anchor_ad(
    evidence: dict[str, Any],
    allocations: list[dict[str, Any]],
) -> dict[str, Any] | None:
    ads_by_id = {a["ad_id"]: a for a in evidence.get("campaign_ads", [])}
    if allocations:
        aid = allocations[0]["ad_variant_id"]
        if aid in ads_by_id:
            return ads_by_id[aid]
    if evidence.get("campaign_ads"):
        return evidence["campaign_ads"][0]
    return None


def _pick_peer_ad(evidence: dict[str, Any]) -> dict[str, Any] | None:
    peers = evidence.get("peer_ads") or []
    return peers[0] if peers else None


def _build_deterministic_comparisons(
    evidence: dict[str, Any],
    request: dict[str, Any],
    constraints: dict[str, Any],
    unallocated_usd: float,
    allocations: list[dict[str, Any]],
    creative_summaries: dict[str, dict[str, Any]],
) -> list[dict[str, Any]]:
    objective = request["objective"]
    sec_metric = request["secondary_metric"]
    sec_op = request["secondary_operator"]
    sec_limit = float(request["secondary_limit_pct"])
    out_val = request.get("outcome_value_usd")
    inc_cost = request.get("incentive_cost_usd")

    comparisons: list[dict[str, Any]] = []

    # 1. Analyzed completed A/B comparisons strictly <= as_of
    for ab in evidence.get("ab_tests", []):
        arms = ab.get("arms") or []
        if not arms:
            continue
        arm_ids = [a["arm_id"] for a in arms]
        varied = _split_list_text(arms[0].get("changed_element"), "creative execution difference")
        held_fixed = _split_list_text(arms[0].get("held_fixed"), "audience and placement")

        arm_findings: list[str] = []
        for a in arms:
            prim = compute_primary_metric(
                objective=objective,
                spend_usd=a["spend_usd"],
                qualifying_outcomes=a["qualifying_outcomes"],
                outcome_status=a["outcome_status"],
                outcome_value_usd=out_val,
                incentive_cost_usd=inc_cost,
            )
            sec = compute_secondary_metric(
                metric_name=sec_metric,
                numerator=a["secondary_numerator"],
                denominator=a["secondary_denominator"],
                operator=sec_op,
                limit_pct=sec_limit,
                sec_status=a["secondary_status"],
            )
            pool_note = (
                f" (pooled across {', '.join(a['delivery_ids'])})"
                if len(a["delivery_ids"]) > 1
                else ""
            )
            p_str = (
                f"{prim['name']}={prim['value']} {prim['unit']}"
                if prim["status"] == "confirmed"
                else f"{prim['name']} {prim['status']}"
            )
            if sec["status"] == "confirmed":
                pass_word = "passed" if sec["meets_limit"] else "failed"
                s_str = (
                    f"{sec_metric}={sec['value']}% "
                    f"({a['secondary_numerator']}/{a['secondary_denominator']}, {pass_word} {sec_op} {sec_limit:g}%)"
                )
            else:
                s_str = f"{sec_metric} {sec['status']}"
            arm_findings.append(
                f"{a['arm_id']} ({'/'.join(a['ad_ids'])}{pool_note}, spend=${_clean_usd(a['spend_usd'])}, "
                f"outcomes={a['qualifying_outcomes']}): {p_str}; {s_str}."
            )

        comparisons.append(
            {
                "status": "analyzed",
                "comparison_id": ab["comparison_id"],
                "arms": arm_ids,
                "varied": varied,
                "held_fixed": held_fixed,
                "finding": " ".join(arm_findings),
            }
        )

    # 2. Proposed follow-up test when requested (ZERO generic placeholder arms!)
    if constraints.get("asks_for_proposed_test"):
        target_scope_label = "eligible rollout scope"
        scopes_by_id = {s["scope_id"]: s for s in evidence.get("client_scopes", [])}
        if allocations:
            top_sid = allocations[0]["scope"]["scope_id"]
            sc = scopes_by_id.get(top_sid, {})
            target_scope_label = sc.get("region") or sc.get("country") or top_sid
        elif evidence.get("eligible_scopes"):
            sc = evidence["eligible_scopes"][0]
            target_scope_label = sc.get("region") or sc.get("country") or sc["scope_id"]

        best_seg = _find_best_video_segment(evidence)
        anchor_ad = _pick_anchor_ad(evidence, allocations)
        peer_ad = _pick_peer_ad(evidence) if constraints.get("asks_for_peer_idea") else None

        if best_seg is not None:
            seg_ad_id = best_seg["ad_id"]
            seg_range = best_seg["timestamp_range"]
            arms_prop = [
                f"{seg_ad_id} original opening",
                f"{seg_ad_id} recut opening with {seg_range} segment",
            ]
            varied_prop = [f"opening video scene ({seg_range} moved to opener)"]
        elif peer_ad is not None and anchor_ad is not None:
            a_id = anchor_ad["ad_id"]
            p_id = peer_ad["ad_id"]
            p_ost, p_vis = _extract_ad_visual_detail(creative_summaries.get(p_id))
            p_cue = _short_snippet(peer_ad.get("headline") or p_ost or p_vis or peer_ad.get("body_copy"), 48)
            a_cue = _short_snippet(anchor_ad.get("headline") or anchor_ad.get("cta") or "existing copy", 42)
            arms_prop = [
                f"{a_id} existing angle ({a_cue})",
                f"{a_id} adapting peer {p_id} cue ({p_cue})",
            ]
            varied_prop = [f"value-proposition framing inspired by peer {p_id} ({p_cue})"]
        elif anchor_ad is not None:
            a_id = anchor_ad["ad_id"]
            a_sum = creative_summaries.get(a_id)
            ost, vis = _extract_ad_visual_detail(a_sum)
            hl = _short_snippet(anchor_ad.get("headline") or ost or anchor_ad.get("body_copy"), 44)
            cta = _short_snippet(anchor_ad.get("cta") or "existing CTA", 30)
            arms_prop = [
                f"{a_id} current headline ({hl or cta})",
                f"{a_id} front-loaded eligibility & outcome hook",
            ]
            varied_prop = [
                f"opening headline/copy cue on {a_id}" + (f" (visual: {vis})" if vis else "")
            ]
        else:
            arms_prop = [
                f"{request['campaign_id']} baseline creative copy",
                f"{request['campaign_id']} revised eligibility-first copy",
            ]
            varied_prop = ["opening headline and eligibility cue"]

        obj_verb = (
            "lowers cost per qualifying outcome"
            if objective == "cost_per_outcome"
            else ("increases confirmed outcomes" if objective == "max_confirmed_outcomes" else "increases net value")
        )
        held_fixed_list = [
            f"{target_scope_label} audience",
            "placement",
            "offer",
            f"CTA ({anchor_ad.get('cta')})" if (anchor_ad and anchor_ad.get("cta")) else "CTA",
            "spend per arm",
        ]
        proposed: dict[str, Any] = {
            "status": "proposed",
            "comparison_id": None,
            "arms": arms_prop,
            "varied": varied_prop,
            "held_fixed": held_fixed_list,
            "decision_rule": (
                f"Switch to the revised arm if it {obj_verb} while keeping "
                f"{sec_metric} {sec_op} {sec_limit:g}% after both arms settle."
            ),
        }
        est_cost = constraints.get("estimated_test_cost_usd")
        if est_cost is not None:
            avail = _clean_usd(unallocated_usd)
            proposed["estimated_cost_usd"] = _clean_usd(est_cost)
            proposed["available_for_test_usd"] = avail
            proposed["fits_budget"] = float(est_cost) <= float(unallocated_usd) + 1e-6
        if constraints.get("fits_deadline") is not None:
            proposed["fits_deadline"] = bool(constraints["fits_deadline"])
        comparisons.append(proposed)

    return comparisons


def _build_deterministic_creative_recs(
    evidence: dict[str, Any],
    constraints: dict[str, Any],
    allocations: list[dict[str, Any]],
    creative_summaries: dict[str, dict[str, Any]],
) -> list[dict[str, Any]]:
    recs: list[dict[str, Any]] = []
    best_seg = _find_best_video_segment(evidence)
    if best_seg is not None:
        ad_id = best_seg["ad_id"]
        ost, vis = _extract_ad_visual_detail(creative_summaries.get(ad_id))
        extra = f" (visual/text cue: {ost or vis})" if (ost or vis) else ""
        recs.append(
            {
                "ad_variant_id": ad_id,
                "element": "video opening",
                "reference": best_seg["timestamp_range"],
                "proposed_change": (
                    f"Test a cut of {ad_id} that opens with the {best_seg['timestamp_range']} segment{extra} "
                    f"while holding copy, CTA, offer, and audience fixed."
                ),
                "reason": (
                    f"Segment {best_seg['segment_report_id']} ({best_seg['timestamp_range']}) "
                    f"retained {best_seg.get('retention_pct')}% of viewers "
                    f"({best_seg.get('playbacks_at_end')}/{best_seg.get('playbacks_at_start')} playbacks)."
                ),
                "source_id": best_seg["segment_report_id"],
            }
        )
        return recs

    peer_ad = _pick_peer_ad(evidence) if constraints.get("asks_for_peer_idea") else None
    anchor_ad = _pick_anchor_ad(evidence, allocations)

    if peer_ad is not None and anchor_ad is not None:
        p_id = peer_ad["ad_id"]
        a_id = anchor_ad["ad_id"]
        p_ost, p_vis = _extract_ad_visual_detail(creative_summaries.get(p_id))
        ref_txt = _short_snippet(p_ost or peer_ad.get("headline") or p_vis or peer_ad.get("body_copy"), 72)
        recs.append(
            {
                "ad_variant_id": a_id,
                "element": "offer framing inspired by peer creative",
                "reference": f"Peer {p_id}: {ref_txt}" if ref_txt else f"Peer {p_id}",
                "proposed_change": (
                    f"Test adapting the incentive/framing cue from peer {p_id} ({ref_txt}) on {a_id} "
                    f"while keeping {a_id}'s audience, placement, and CTA ({anchor_ad.get('cta') or 'current CTA'}) fixed."
                ),
                "reason": (
                    f"Peer {p_id} provides a testable creative angle; treat peer metrics only as directional "
                    f"unless audience, goal, and measurement window match."
                ),
                "source_id": p_id,
            }
        )
        return recs

    if constraints.get("asks_for_creative_rec") and anchor_ad is not None:
        a_id = anchor_ad["ad_id"]
        a_sum = creative_summaries.get(a_id)
        ost, vis = _extract_ad_visual_detail(a_sum)
        hl = _short_snippet(anchor_ad.get("headline") or anchor_ad.get("body_copy"), 64)
        cta = anchor_ad.get("cta") or "current CTA"
        ref_parts = [p for p in (hl, ost, vis) if p]
        ref_str = " | ".join(ref_parts[:2]) if ref_parts else f"{a_id} copy/CTA ({cta})"
        if allocations:
            recs.append(
                {
                    "ad_variant_id": a_id,
                    "element": "opening headline and visual hook",
                    "reference": ref_str,
                    "proposed_change": (
                        f"Keep {a_id}'s winning offer and CTA ({cta}) and test a clearer eligibility/value "
                        f"opening line against the current headline ({hl or a_id}) in a controlled A/B test."
                    ),
                    "reason": f"{a_id} met the secondary limit with confirmed primary performance by as_of.",
                    "source_id": a_id,
                }
            )
        else:
            recs.append(
                {
                    "ad_variant_id": a_id,
                    "element": "headline and eligibility framing",
                    "reference": ref_str,
                    "proposed_change": (
                        f"Revise {a_id} ({hl or a_id}) to surface offer eligibility upfront and reduce "
                        f"secondary-metric friction before committing rollout budget."
                    ),
                    "reason": "No eligible variant met all confirmed primary and secondary requirements at cutoff.",
                    "source_id": a_id,
                }
            )
    return recs


def _build_deterministic_evidence_refs(
    evidence: dict[str, Any],
    request: dict[str, Any],
    decision_metrics: list[dict[str, Any]],
    allocations: list[dict[str, Any]],
    creative_recs: list[dict[str, Any]],
    constraints: dict[str, Any],
) -> list[dict[str, Any]]:
    refs: list[dict[str, Any]] = []
    seen: set[str] = set()

    def _add(source_id: str | None, detail: str) -> None:
        if not source_id or source_id in seen:
            return
        seen.add(source_id)
        refs.append({"source_id": source_id, "detail": detail})

    _add(
        request["case_id"],
        (
            f"Objective={request['objective']}, budget=${_clean_usd(float(request['budget_usd']))}, "
            f"secondary limit {request['secondary_metric']} {request['secondary_operator']} "
            f"{request['secondary_limit_pct']}%, cutoff={request['as_of']}."
        ),
    )

    brief = evidence.get("campaign_brief")
    if brief and brief.get("filename"):
        _add(brief["filename"], f"Campaign brief for {request['campaign_id']} ({brief.get('title')}).")

    for sc in evidence.get("eligible_scopes", []):
        cap_str = (
            f"${_clean_usd(float(sc['max_spend_usd']))}"
            if sc.get("max_spend_usd") is not None
            else "no scope cap"
        )
        loc = sc.get("region") or sc.get("country") or sc["scope_id"]
        _add(sc["scope_id"], f"Eligible placement in {loc} ({cap_str} cap).")

    for ab in evidence.get("ab_tests", []):
        _add(
            ab["comparison_id"],
            f"Completed A/B comparison reported on {ab['reported_on']} with {len(ab['arms'])} arms.",
        )

    active_limits = evidence.get("active_ad_limits", {})
    for (sid, aid), lim in sorted(active_limits.items()):
        cap_s = (
            f"max_spend_usd=${_clean_usd(float(lim['max_spend_usd']))}"
            if lim.get("max_spend_usd") is not None
            else "limit"
        )
        _add(
            lim["limit_id"],
            f"Active ad limit for ({aid}, {sid}) effective {lim['effective_on']}: {cap_s}.",
        )

    deliveries_by_id = {d["delivery_id"]: d for d in evidence.get("deliveries", [])}
    funded_pairs = {(a["scope"]["scope_id"], a["ad_variant_id"]) for a in allocations}

    for dm in decision_metrics:
        aid = dm["ad_variant_id"]
        sid = dm["scope"]["scope_id"]
        for did in dm.get("delivery_ids", []):
            d = deliveries_by_id.get(did)
            if d and ((sid, aid) in funded_pairs or len(decision_metrics) <= 8):
                _add(
                    did,
                    f"{aid} ran in {sid} on {d['delivery_date']} with spend=${_clean_usd(float(d['spend_usd']))}.",
                )
        for rid in dm.get("outcome_report_ids", []):
            _add(
                rid,
                f"Qualifying outcome report for ({aid}, {sid}): status={dm['primary']['status']}, "
                f"outcomes={dm['qualifying_outcomes']}.",
            )
        for rid in dm.get("secondary_report_ids", []):
            sec = dm["secondary"]
            if sec["status"] == "confirmed":
                _add(
                    rid,
                    f"{sec['name']} for ({aid}, {sid}) was {sec['value']}% "
                    f"({sec.get('numerator')}/{sec.get('denominator')}).",
                )
            else:
                _add(rid, f"{sec['name']} for ({aid}, {sid}) status is {sec['status']} at cutoff.")

    if constraints.get("asks_for_peer_idea"):
        for pa in evidence.get("peer_ads", []):
            _add(pa["ad_id"], f"Peer creative {pa['ad_id']} ({pa.get('headline') or pa.get('format')}).")

    for cr in creative_recs:
        if cr.get("source_id"):
            _add(cr["source_id"], cr.get("reason") or f"Creative evidence for {cr.get('ad_variant_id')}.")

    return refs


def _build_deterministic_rationale(
    request: dict[str, Any],
    allocations: list[dict[str, Any]],
    unallocated_usd: float,
    constraints: dict[str, Any],
    comparisons: list[dict[str, Any]],
    baseline_dm: list[dict[str, Any]],
) -> str:
    budget = _clean_usd(float(request["budget_usd"]))
    sec_m = request["secondary_metric"]
    sec_op = request["secondary_operator"]
    sec_lim = request["secondary_limit_pct"]
    as_of = request["as_of"]

    parts: list[str] = []
    if allocations:
        alloc_desc = ", ".join(
            f"${a['allocation_usd']} to {a['ad_variant_id']} in {a['scope']['scope_id']}"
            for a in allocations
        )
        parts.append(
            f"Allocated {alloc_desc} (leaving ${_clean_usd(unallocated_usd)} of ${budget} unallocated) "
            f"based on confirmed results by {as_of} that satisfy {sec_m} {sec_op} {sec_lim:g}%."
        )
    else:
        parts.append(
            f"Left the full ${budget} budget unallocated as of {as_of} because no eligible placement "
            f"had confirmed primary and secondary results meeting {sec_m} {sec_op} {sec_lim:g}% "
            f"under the active caps and request constraints."
        )

    if constraints.get("min_confirmed_outcomes", 0) > 0:
        parts.append(
            f"Applied the minimum threshold of {constraints['min_confirmed_outcomes']} confirmed outcomes."
        )
    if constraints.get("single_full_block"):
        parts.append("Evaluated bookings as mutually exclusive full-block reservations.")
    if constraints.get("shared_caps"):
        sc = constraints["shared_caps"][0]
        parts.append(
            f"Enforced the active shared cap of ${_clean_usd(sc['max_spend_usd'])} "
            f"(effective {sc['effective_on']}) across {', '.join(sc['ad_ids'])}."
        )
    wc = constraints.get("worst_case_bound")
    if wc:
        parts.append(
            f"For the {wc['cohort_size']}-item audit cohort ({wc['adjudicated']} adjudicated, "
            f"{wc['unresolved']} unresolved), best-case rate is {wc['best_case_pct']}%, "
            f"worst-case rate is {wc['worst_case_pct']}%, and at most {wc['max_additional_tolerable']} "
            f"additional bad outcomes can be tolerated."
        )
    for cp in comparisons:
        if cp.get("status") == "proposed" and cp.get("estimated_cost_usd") is not None:
            fit_word = "fits" if cp.get("fits_budget") else "exceeds"
            dl_note = ""
            if cp.get("fits_deadline") is not None:
                dl_note = (
                    " and settles by the deadline"
                    if cp["fits_deadline"]
                    else " but cannot settle by the stated deadline"
                )
            parts.append(
                f"The proposed A/B test costs ${cp['estimated_cost_usd']}, which {fit_word} the "
                f"${cp['available_for_test_usd']} available after rollout{dl_note}."
            )

    pending_pairs = [
        f"{m['ad_variant_id']} ({m['scope']['scope_id']})"
        for m in baseline_dm
        if m["primary"]["status"] in ("pending", "unavailable")
        or m["secondary"]["status"] in ("pending", "unavailable")
    ]
    if pending_pairs:
        sample_p = ", ".join(pending_pairs[:3])
        extra_cnt = f" (+{len(pending_pairs) - 3} more)" if len(pending_pairs) > 3 else ""
        parts.append(
            f"What would change the plan: if pending/unavailable reports for {sample_p}{extra_cnt} "
            f"settle with {sec_m} {sec_op} {sec_lim:g}% and beat the funded option's primary efficiency, "
            f"reallocate available budget toward them."
        )
    return " ".join(parts)


def _compact_peer_deliveries(evidence: dict[str, Any]) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for d in evidence.get("peer_deliveries", []):
        sc = d.get("scope") or {}
        out.append(
            {
                "delivery_id": d["delivery_id"],
                "ad_id": d["ad_id"],
                "scope_id": d["scope_id"],
                "market": sc.get("region") or sc.get("country"),
                "audience": sc.get("audience"),
                "placement": sc.get("placement"),
                "delivery_date": d.get("delivery_date"),
                "spend_usd": d.get("spend_usd"),
                "outcome_status": d["target_outcome"]["status"],
                "qualifying_outcomes": d["target_outcome"]["count"],
                "secondary_status": d["target_secondary"]["status"],
                "secondary_numerator": d["target_secondary"]["numerator"],
                "secondary_denominator": d["target_secondary"]["denominator"],
                "secondary_window_days": d["target_secondary"]["window_days"],
            }
        )
    return out


def _build_llm_user_prompt(
    request: dict[str, Any],
    evidence: dict[str, Any],
    baseline_dm: list[dict[str, Any]],
    baseline_plan: dict[str, Any],
    constraints: dict[str, Any],
    creative_summaries: dict[str, dict[str, Any]],
) -> str:
    brief = evidence.get("campaign_brief") or {}
    brief_text = (brief.get("content") or "")[:1800]

    payload: dict[str, Any] = {
        "request": {
            "case_id": request["case_id"],
            "campaign_id": request["campaign_id"],
            "as_of": request["as_of"],
            "budget_usd": request["budget_usd"],
            "objective": request["objective"],
            "success_event": request["success_event"],
            "outcome_value_usd": request.get("outcome_value_usd"),
            "incentive_cost_usd": request.get("incentive_cost_usd"),
            "secondary_metric": request["secondary_metric"],
            "secondary_operator": request["secondary_operator"],
            "secondary_limit_pct": request["secondary_limit_pct"],
            "question": request["question"],
        },
        "campaign_brief_excerpt": brief_text,
        "parsed_constraints": constraints,
        "eligible_scopes": evidence.get("eligible_scopes", []),
        "ineligible_scopes": evidence.get("ineligible_scopes", []),
        "active_ad_limits": list(evidence.get("active_ad_limits", {}).values()),
        "future_ad_limits_not_yet_effective": evidence.get("future_ad_limits", []),
        "ab_tests_cutoff_filtered": evidence.get("ab_tests", []),
        "deterministic_decision_metrics": _format_dm_for_output(baseline_dm),
        "deterministic_baseline_plan": baseline_plan,
        "creative_summaries": creative_summaries,
        "valid_source_ids": sorted(collect_valid_source_ids(evidence, request)),
    }
    if constraints.get("asks_for_peer_idea") or evidence.get("peer_deliveries"):
        payload["peer_deliveries"] = _compact_peer_deliveries(evidence)

    return (
        "Produce the final campaign plan JSON for this case. Keep allocations, unallocated_budget_usd, "
        "and decision_metrics identical to the frozen deterministic baseline. Use the question, "
        "creative_summaries (including on_screen_text, visual_elements, video_segments), ab_tests, and "
        "peer_deliveries to write high-signal creative_recommendations, concrete non-placeholder "
        "comparisons, grounded evidence_refs, and a conditional rationale.\n\n"
        + json.dumps(payload, ensure_ascii=False)
    )


def _freeze_money_path(
    candidate: dict[str, Any],
    baseline: dict[str, Any],
    trace: dict[str, Any],
) -> dict[str, Any]:
    """Always lock allocations, unallocated_budget_usd, and decision_metrics to deterministic baseline."""
    frozen = dict(candidate)
    cand_allocs = candidate.get("allocations")
    cand_unalloc = candidate.get("unallocated_budget_usd")
    if cand_allocs != baseline["allocations"] or cand_unalloc != baseline["unallocated_budget_usd"]:
        trace["llm_allocation_override_discarded"] = {
            "llm_allocations": cand_allocs,
            "llm_unallocated_budget_usd": cand_unalloc,
            "baseline_allocations": baseline["allocations"],
            "baseline_unallocated_budget_usd": baseline["unallocated_budget_usd"],
        }
    frozen["allocations"] = baseline["allocations"]
    frozen["unallocated_budget_usd"] = baseline["unallocated_budget_usd"]
    frozen["decision_metrics"] = baseline["decision_metrics"]

    # Re-sync proposed test available_for_test_usd & fits_budget to frozen unallocated_budget_usd
    if isinstance(frozen.get("comparisons"), list):
        synced_cmps: list[dict[str, Any]] = []
        base_unalloc = _clean_usd(float(baseline["unallocated_budget_usd"]))
        for cp in frozen["comparisons"]:
            if isinstance(cp, dict) and cp.get("status") == "proposed":
                cp = dict(cp)
                if cp.get("available_for_test_usd") is not None:
                    cp["available_for_test_usd"] = base_unalloc
                    if cp.get("estimated_cost_usd") is not None:
                        cp["fits_budget"] = float(cp["estimated_cost_usd"]) <= float(base_unalloc) + 1e-6
            synced_cmps.append(cp)
        frozen["comparisons"] = synced_cmps

    return frozen


def _merge_guarded_fallback(
    candidate: dict[str, Any] | None,
    baseline: dict[str, Any],
    evidence: dict[str, Any],
    request: dict[str, Any],
    baseline_dm: list[dict[str, Any]],
    constraints: dict[str, Any],
) -> dict[str, Any]:
    """Safely enforce deterministic money/caps/valid source_ids while preserving valid LLM insights."""
    if not isinstance(candidate, dict):
        return baseline

    valid_sids = collect_valid_source_ids(evidence, request)
    merged = dict(baseline)

    # Preserve LLM rationale if non-empty
    if isinstance(candidate.get("rationale"), str) and candidate["rationale"].strip():
        merged["rationale"] = candidate["rationale"].strip()

    # Preserve LLM creative_recommendations if schema-valid
    cand_cr = candidate.get("creative_recommendations")
    if isinstance(cand_cr, list) and all(isinstance(x, dict) for x in cand_cr):
        clean_cr = []
        for cr in cand_cr:
            if not (isinstance(cr.get("element"), str) and cr["element"].strip()):
                continue
            if not (isinstance(cr.get("proposed_change"), str) and cr["proposed_change"].strip()):
                continue
            src = cr.get("source_id")
            if src is not None and src not in valid_sids:
                cr = {k: v for k, v in cr.items() if k != "source_id"}
            clean_cr.append(cr)
        if clean_cr:
            merged["creative_recommendations"] = clean_cr

    # Preserve valid non-placeholder LLM proposed comparisons if baseline also has them
    cand_cmps = candidate.get("comparisons")
    if isinstance(cand_cmps, list) and all(isinstance(x, dict) for x in cand_cmps):
        base_analyzed = [c for c in baseline["comparisons"] if c.get("status") == "analyzed"]
        clean_props: list[dict[str, Any]] = []
        base_unalloc = _clean_usd(float(baseline["unallocated_budget_usd"]))
        for cp in cand_cmps:
            if cp.get("status") != "proposed":
                continue
            arms = cp.get("arms")
            varied = cp.get("varied")
            hf = cp.get("held_fixed")
            dr = cp.get("decision_rule")
            if (
                isinstance(arms, list) and arms and all(isinstance(x, str) and not is_placeholder_text(x) for x in arms)
                and isinstance(varied, list) and varied and all(isinstance(x, str) and not is_placeholder_text(x) for x in varied)
                and isinstance(hf, list) and hf and all(isinstance(x, str) and x.strip() for x in hf)
                and isinstance(dr, str) and dr.strip()
            ):
                cp_copy = dict(cp)
                cp_copy["comparison_id"] = None
                if cp_copy.get("available_for_test_usd") is not None:
                    cp_copy["available_for_test_usd"] = base_unalloc
                    if cp_copy.get("estimated_cost_usd") is not None:
                        cp_copy["fits_budget"] = float(cp_copy["estimated_cost_usd"]) <= float(base_unalloc) + 1e-6
                clean_props.append(cp_copy)
        if clean_props:
            merged["comparisons"] = base_analyzed + clean_props

    ok, _ = validate_plan(merged, evidence, request, baseline_dm, constraints)
    return merged if ok else baseline


def _plan_to_csv_row(case_id: str, plan: dict[str, Any]) -> dict[str, str]:
    def _dump(arr: list[dict[str, Any]]) -> str:
        return json.dumps(arr, separators=(",", ":"), ensure_ascii=False)

    unalloc = _clean_usd(float(plan["unallocated_budget_usd"]))
    rationale = " ".join(str(plan["rationale"]).split())
    return {
        "case_id": case_id,
        "allocations_json": _dump(plan["allocations"]),
        "unallocated_budget_usd": str(unalloc),
        "decision_metrics_json": _dump(plan["decision_metrics"]),
        "creative_recommendations_json": _dump(plan["creative_recommendations"]),
        "comparisons_json": _dump(plan["comparisons"]),
        "evidence_refs_json": _dump(plan["evidence_refs"]),
        "rationale": rationale,
    }


def _assert_budget_invariant(plan: dict[str, Any], budget_usd: float, case_id: str) -> None:
    alloc_sum = sum(float(a["allocation_usd"]) for a in plan["allocations"])
    unalloc = float(plan["unallocated_budget_usd"])
    assert round(alloc_sum + unalloc, 2) == round(float(budget_usd), 2), (
        f"[{case_id}] Post-merge budget invariant violated: "
        f"{alloc_sum:.2f} + {unalloc:.2f} != {float(budget_usd):.2f}"
    )


def run_case(
    store: DatasetStore,
    request: dict[str, Any],
    creative_catalog: CreativeCatalog,
    mode: str = "deterministic",
    llm_client: LLMClient | None = None,
    use_vision: bool = False,
    traces_dir: Path | None = None,
    resume: bool = False,
) -> dict[str, str]:
    """Execute the full agent pipeline for a single marketing request and return its CSV row."""
    case_id = request["case_id"]
    trace_path = (traces_dir / f"{case_id}.json") if traces_dir is not None else None

    if resume and trace_path is not None and trace_path.is_file():
        try:
            saved = json.loads(trace_path.read_text(encoding="utf-8"))
            if isinstance(saved.get("csv_row"), dict) and saved["csv_row"].get("case_id") == case_id:
                if llm_client is not None and llm_client.usage_tracker is not None:
                    for att in saved.get("llm_attempts") or []:
                        if att.get("provider") and att.get("model"):
                            llm_client.usage_tracker.record(
                                provider=att["provider"],
                                model=att["model"],
                                input_tokens=int(att.get("input_tokens") or 0),
                                output_tokens=int(att.get("output_tokens") or 0),
                                cost_usd=att.get("cost_usd"),
                                case_id=case_id,
                                purpose="plan_resumed",
                                latency_ms=int(att.get("latency_ms") or 0),
                            )
                return saved["csv_row"]
        except Exception:
            pass

    # Step A: Retrieve strictly as_of-filtered evidence & deterministic decision metrics
    evidence = retrieve_case_evidence(store, request)
    baseline_dm = build_decision_metrics(evidence, request, include_ineligible=False)

    # Step B: Parse question constraints & apply any question-embedded signed contribution terms
    constraints = parse_question_constraints(request, evidence=evidence)
    ad_contribs: dict[str, float] = constraints.get("ad_contributions") or {}
    if request["objective"] == "net_value" and ad_contribs:
        inc_cost = request.get("incentive_cost_usd")
        for item in baseline_dm:
            aid = item["ad_variant_id"]
            if item.get("effective_outcome_value_usd") is None and aid in ad_contribs:
                eff_val = ad_contribs[aid]
                item["effective_outcome_value_usd"] = eff_val
                out_st = (
                    "confirmed"
                    if item["qualifying_outcomes"] is not None
                    else item["primary"]["status"]
                )
                item["primary"] = compute_primary_metric(
                    objective="net_value",
                    spend_usd=item["spend_usd"],
                    qualifying_outcomes=item["qualifying_outcomes"],
                    outcome_status=out_st,
                    outcome_value_usd=eff_val,
                    incentive_cost_usd=inc_cost,
                )

    solved = solve_budget_allocation(
        decision_metrics=baseline_dm,
        evidence=evidence,
        request=request,
        min_confirmed_outcomes=constraints["min_confirmed_outcomes"],
        single_full_block=constraints["single_full_block"],
        shared_caps=constraints["shared_caps"] or None,
    )
    allocs = solved["allocations"]
    unalloc = solved["unallocated_budget_usd"]

    # Load cached multimodal creative summaries (0 API cost when cached or use_vision=False)
    creative_summaries = creative_catalog.summarize_case_creatives(
        evidence=evidence,
        llm_client=llm_client if (mode == "llm" and use_vision) else None,
        use_vision=(mode == "llm" and use_vision),
    )

    # Build deterministic baseline components (zero placeholder arms, grounded in creative_catalog)
    dm_out = _format_dm_for_output(baseline_dm)
    cmps_out = _build_deterministic_comparisons(
        evidence, request, constraints, float(unalloc), allocs, creative_summaries
    )
    crs_out = _build_deterministic_creative_recs(evidence, constraints, allocs, creative_summaries)
    refs_out = _build_deterministic_evidence_refs(
        evidence, request, baseline_dm, allocs, crs_out, constraints
    )
    rationale_out = _build_deterministic_rationale(
        request, allocs, float(unalloc), constraints, cmps_out, baseline_dm
    )

    baseline_plan: dict[str, Any] = {
        "allocations": allocs,
        "unallocated_budget_usd": unalloc,
        "decision_metrics": dm_out,
        "creative_recommendations": crs_out,
        "comparisons": cmps_out,
        "evidence_refs": refs_out,
        "rationale": rationale_out,
    }
    _assert_budget_invariant(baseline_plan, float(request["budget_usd"]), case_id)

    trace: dict[str, Any] = {
        "case_id": case_id,
        "campaign_id": request["campaign_id"],
        "as_of": request["as_of"],
        "mode": mode,
        "constraints": constraints,
        "evidence_summary": {
            "eligible_scopes": [s["scope_id"] for s in evidence.get("eligible_scopes", [])],
            "ineligible_scopes": [s["scope_id"] for s in evidence.get("ineligible_scopes", [])],
            "deliveries_count": len(evidence.get("deliveries", [])),
            "ab_tests": [ab["comparison_id"] for ab in evidence.get("ab_tests", [])],
            "active_ad_limits": [l["limit_id"] for l in evidence.get("active_ad_limits", {}).values()],
        },
        "baseline_allocations": allocs,
        "baseline_unallocated_budget_usd": unalloc,
        "llm_attempts": [],
        "fallback_used": False,
    }

    final_plan = baseline_plan

    # Step C: LLM synthesis (creative/comparisons/evidence_refs/rationale) with FROZEN money path + 1-shot repair guard
    if mode == "llm" and llm_client is not None:
        user_prompt = _build_llm_user_prompt(
            request=request,
            evidence=evidence,
            baseline_dm=baseline_dm,
            baseline_plan=baseline_plan,
            constraints=constraints,
            creative_summaries=creative_summaries,
        )

        candidate: dict[str, Any] | None = None
        last_errors: list[str] = []

        for attempt_idx in range(2):
            prompt_to_send = user_prompt
            if attempt_idx == 1:
                prompt_to_send = (
                    user_prompt
                    + "\n\nYOUR PREVIOUS OUTPUT FAILED THESE DETERMINISTIC GUARD CHECKS:\n- "
                    + "\n- ".join(last_errors)
                    + "\nFix every error and return the corrected JSON object only."
                )
            try:
                raw_cand, call_res = llm_client.complete_json(
                    system_prompt=_SYSTEM_PROMPT,
                    user_prompt=prompt_to_send,
                    temperature=0.0,
                    max_tokens=4096,
                    case_id=case_id,
                    purpose="plan" if attempt_idx == 0 else "plan_repair",
                )
                # Stage 1: ALWAYS freeze money path to deterministic baseline before validation
                cand = _freeze_money_path(raw_cand, baseline_plan, trace)
                ok, errs = validate_plan(cand, evidence, request, baseline_dm, constraints)
                trace["llm_attempts"].append(
                    {
                        "attempt": attempt_idx + 1,
                        "provider": call_res.provider,
                        "model": call_res.model,
                        "input_tokens": call_res.input_tokens,
                        "output_tokens": call_res.output_tokens,
                        "cost_usd": call_res.cost_usd,
                        "latency_ms": call_res.latency_ms,
                        "guard_passed": ok,
                        "guard_errors": errs,
                    }
                )
                candidate = cand
                last_errors = errs
                if ok:
                    final_plan = cand
                    break
            except Exception as exc:
                last_errors = [f"LLM call/parse exception: {exc}"]
                trace["llm_attempts"].append(
                    {
                        "attempt": attempt_idx + 1,
                        "guard_passed": False,
                        "guard_errors": last_errors,
                    }
                )
        else:
            trace["fallback_used"] = True
            final_plan = _merge_guarded_fallback(
                candidate=candidate,
                baseline=baseline_plan,
                evidence=evidence,
                request=request,
                baseline_dm=baseline_dm,
                constraints=constraints,
            )

    _assert_budget_invariant(final_plan, float(request["budget_usd"]), case_id)
    csv_row = _plan_to_csv_row(case_id, final_plan)
    trace["csv_row"] = csv_row

    if trace_path is not None:
        trace_path.parent.mkdir(parents=True, exist_ok=True)
        trace_path.write_text(
            json.dumps(trace, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )

    return csv_row


def run_batch(
    requests: list[dict[str, Any]],
    dataset_dir: str | Path = "dataset",
    mode: str = "deterministic",
    llm_client: LLMClient | None = None,
    use_vision: bool = False,
    concurrency: int = 4,
    traces_dir: str | Path | None = "code/traces",
    cache_path: str | Path = "code/cache/creative_catalog.json",
    resume: bool = False,
) -> list[dict[str, str]]:
    """Run the agent over a list of requests with concurrency while preserving exact row order."""
    traces_p = Path(traces_dir) if traces_dir is not None else None
    catalog = CreativeCatalog(dataset_dir=dataset_dir, cache_path=cache_path)

    results_by_id: dict[str, dict[str, str]] = {}

    def _worker(req: dict[str, Any]) -> tuple[str, dict[str, str]]:
        with DatasetStore(dataset_dir=dataset_dir) as store:
            row = run_case(
                store=store,
                request=req,
                creative_catalog=catalog,
                mode=mode,
                llm_client=llm_client,
                use_vision=use_vision,
                traces_dir=traces_p,
                resume=resume,
            )
        return req["case_id"], row

    workers = max(1, int(concurrency))
    if workers == 1 or len(requests) <= 1:
        with DatasetStore(dataset_dir=dataset_dir) as store:
            for req in requests:
                row = run_case(
                    store=store,
                    request=req,
                    creative_catalog=catalog,
                    mode=mode,
                    llm_client=llm_client,
                    use_vision=use_vision,
                    traces_dir=traces_p,
                    resume=resume,
                )
                results_by_id[req["case_id"]] = row
    else:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            futs = [pool.submit(_worker, req) for req in requests]
            done_cnt = 0
            total_cnt = len(requests)
            for fut in as_completed(futs):
                cid, row = fut.result()
                results_by_id[cid] = row
                done_cnt += 1
                if done_cnt % 50 == 0 or done_cnt == total_cnt:
                    print(f"  Progress: {done_cnt}/{total_cnt} cases completed", flush=True)

    catalog.save()
    return [results_by_id[req["case_id"]] for req in requests]
