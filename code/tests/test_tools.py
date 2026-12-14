"""Comprehensive pytest suite for code/tools against all 37 sample plans and DB edge cases."""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import pytest

CODE_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = CODE_DIR.parent
if str(CODE_DIR) not in sys.path:
    sys.path.insert(0, str(CODE_DIR))

from tools.db import DatasetStore, load_requests, parse_media_paths
from tools.evidence import (
    classify_secondary_report,
    format_ms_timestamp,
    format_segment_range,
    retrieve_case_evidence,
)
from tools.metrics import (
    build_decision_metrics,
    compute_primary_metric,
    compute_secondary_metric,
    extract_signed_contribution,
    solve_budget_allocation,
)

DATASET_DIR = REPO_ROOT / "dataset"
SAMPLE_REQUESTS_CSV = DATASET_DIR / "sample_marketing_requests.csv"
SAMPLE_OUTPUT_CSV = DATASET_DIR / "sample_output.csv"
SCORED_REQUESTS_CSV = DATASET_DIR / "marketing_requests.csv"


@pytest.fixture(scope="module")
def store() -> DatasetStore:
    s = DatasetStore(DATASET_DIR)
    yield s
    s.close()


@pytest.fixture(scope="module")
def sample_requests() -> list[dict]:
    return load_requests(SAMPLE_REQUESTS_CSV)


@pytest.fixture(scope="module")
def sample_outputs() -> dict[str, dict]:
    with SAMPLE_OUTPUT_CSV.open("r", encoding="utf-8", newline="") as f:
        return {row["case_id"]: row for row in csv.DictReader(f)}


# ---- 1. DB & Brief Loader Tests ----


def test_all_30_campaign_briefs_loaded(store: DatasetStore) -> None:
    briefs = store.list_campaign_briefs()
    assert len(briefs) == 30
    for idx in range(1, 31):
        cid = f"campaign_{idx:02d}"
        assert cid in briefs
        assert briefs[cid]["content"]
        assert briefs[cid]["title"]


def test_parse_media_paths_carousels(store: DatasetStore) -> None:
    assert parse_media_paths("") == []
    assert parse_media_paths(None) == []
    assert parse_media_paths("media/a.jpg\nmedia/b.jpg\n") == ["media/a.jpg", "media/b.jpg"]

    # Verify every media file referenced in ads.sqlite exists on disk after splitting
    all_ads = store.query("ads", "SELECT ad_id, media_path FROM ads")
    assert len(all_ads) == 221
    for ad in all_ads:
        for rel in parse_media_paths(ad["media_path"]):
            assert (DATASET_DIR / rel).exists(), f"Missing media file {rel} for {ad['ad_id']}"


# ---- 2. Video Timestamp Formatting Tests ----


def test_video_timestamp_formatting() -> None:
    assert format_ms_timestamp(0) == "00:00"
    assert format_ms_timestamp(3000) == "00:03"
    assert format_ms_timestamp(4000) == "00:04"
    assert format_ms_timestamp(7800) == "00:07.8"
    assert format_ms_timestamp(65000) == "01:05"
    assert format_segment_range(3000, 4000) == "00:03–00:04"
    assert format_segment_range(4000, 7800) == "00:04–00:07.8"


# ---- 3. Strict as_of Cutoff & Evidence Retrieval Tests ----


def test_strict_as_of_cutoff_on_all_samples(
    store: DatasetStore, sample_requests: list[dict]
) -> None:
    for req in sample_requests:
        ev = retrieve_case_evidence(store, req)
        as_of = req["as_of"]

        for lim in ev["active_ad_limits"].values():
            assert lim["reported_on"] <= as_of
            assert lim["effective_on"] <= as_of

        for flim in ev["future_ad_limits"]:
            assert flim["reported_on"] <= as_of
            assert flim["effective_on"] > as_of

        for d in ev["deliveries"]:
            assert d["delivery_date"] <= as_of
            for rep in d["outcome_reports"].values():
                if rep["reported_on"] is not None:
                    assert rep["reported_on"] <= as_of
            for rep in d["secondary_reports"].values():
                if rep["reported_on"] is not None:
                    assert rep["reported_on"] <= as_of
            for seg in d["video_segments"]:
                assert seg["reported_on"] <= as_of
                assert "–" in seg["timestamp_range"]

        for comp in ev["ab_tests"]:
            assert comp["reported_on"] <= as_of


def test_future_ad_limits_filtered_out_on_scored_case(store: DatasetStore) -> None:
    scored_reqs = {r["case_id"]: r for r in load_requests(SCORED_REQUESTS_CSV)}
    # case_59 has signed finance terms + a trap "Next-cycle finance revision" row
    req = scored_reqs["case_59"]
    ev = retrieve_case_evidence(store, req)
    assert len(ev["active_ad_limits"]) > 0
    for lim in ev["active_ad_limits"].values():
        assert lim["effective_on"] <= req["as_of"]
        assert "not approved" not in lim["reason"].lower()
        contrib = extract_signed_contribution(lim)
        assert contrib is not None and contrib > 0


def test_multi_delivery_ab_arm_pooling(store: DatasetStore) -> None:
    scored_reqs = load_requests(SCORED_REQUESTS_CSV)
    pooled_multi_found = 0
    for req in scored_reqs:
        ev = retrieve_case_evidence(store, req)
        for comp in ev["ab_tests"]:
            for arm in comp["arms"]:
                if len(arm["delivery_ids"]) > 1:
                    pooled_multi_found += 1
                    assert arm["spend_usd"] > 0
    assert pooled_multi_found >= 10


# ---- 4. Full 37-Sample Verification Against dataset/sample_output.csv ----


def _normalize_allocs(allocs: list[dict]) -> dict[tuple[str, str], float]:
    out: dict[tuple[str, str], float] = {}
    for a in allocs:
        key = (a["ad_variant_id"], a["scope"]["scope_id"])
        out[key] = round(float(a["allocation_usd"]), 2)
    return out


def test_all_37_sample_decision_metrics_match(
    store: DatasetStore,
    sample_requests: list[dict],
    sample_outputs: dict[str, dict],
) -> None:
    assert len(sample_requests) == 37
    mismatches: list[str] = []

    for req in sample_requests:
        cid = req["case_id"]
        expected_dms = json.loads(sample_outputs[cid]["decision_metrics_json"])
        ev = retrieve_case_evidence(store, req)
        computed_dms = build_decision_metrics(ev, req, include_ineligible=False)
        computed_by_key = {
            (d["ad_variant_id"], d["scope"]["scope_id"]): d for d in computed_dms
        }

        for exp in expected_dms:
            key = (exp["ad_variant_id"], exp["scope"]["scope_id"])
            if key not in computed_by_key:
                mismatches.append(f"{cid} missing {key}")
                continue
            got = computed_by_key[key]

            # Primary checks
            ep, gp = exp["primary"], got["primary"]
            if ep["name"] != gp["name"] or ep["unit"] != gp["unit"] or ep["status"] != gp["status"]:
                mismatches.append(f"{cid} {key} primary meta: exp={ep} got={gp}")
            elif ep["value"] is None:
                if gp["value"] is not None:
                    mismatches.append(f"{cid} {key} primary val: exp=None got={gp['value']}")
            elif gp["value"] is None or abs(float(ep["value"]) - float(gp["value"])) > 0.011:
                mismatches.append(f"{cid} {key} primary val: exp={ep['value']} got={gp['value']}")

            # Secondary checks
            es, gs = exp["secondary"], got["secondary"]
            if (
                es["name"] != gs["name"]
                or es["status"] != gs["status"]
                or es["operator"] != gs["operator"]
                or es["meets_limit"] != gs["meets_limit"]
            ):
                mismatches.append(f"{cid} {key} secondary meta: exp={es} got={gs}")
            elif es["value"] is None:
                if gs["value"] is not None:
                    mismatches.append(f"{cid} {key} secondary val: exp=None got={gs['value']}")
            elif gs["value"] is None or abs(float(es["value"]) - float(gs["value"])) > 0.011:
                mismatches.append(f"{cid} {key} secondary val: exp={es['value']} got={gs['value']}")

    assert not mismatches, "Decision metric mismatches:\n" + "\n".join(mismatches[:20])


def test_all_37_sample_allocations_match(
    store: DatasetStore,
    sample_requests: list[dict],
    sample_outputs: dict[str, dict],
) -> None:
    mismatches: list[str] = []

    for req in sample_requests:
        cid = req["case_id"]
        exp_allocs = _normalize_allocs(json.loads(sample_outputs[cid]["allocations_json"]))
        exp_unalloc = round(float(sample_outputs[cid]["unallocated_budget_usd"]), 2)

        ev = retrieve_case_evidence(store, req)
        dms = build_decision_metrics(ev, req, include_ineligible=False)
        solved = solve_budget_allocation(dms, ev, req)
        got_allocs = _normalize_allocs(solved["allocations"])
        got_unalloc = round(float(solved["unallocated_budget_usd"]), 2)

        if exp_allocs != got_allocs or abs(exp_unalloc - got_unalloc) > 0.01:
            mismatches.append(
                f"{cid}: exp_allocs={exp_allocs} (unalloc={exp_unalloc}) != "
                f"got_allocs={got_allocs} (unalloc={got_unalloc})"
            )

    assert not mismatches, "Allocation mismatches:\n" + "\n".join(mismatches)


# ---- 5. Edge-Case Unit Tests ----


def test_edge_case_metric_statuses_and_solver() -> None:
    # Zero outcomes -> cost_per_outcome unavailable
    p = compute_primary_metric("cost_per_outcome", 50.0, 0, "confirmed")
    assert p["value"] is None and p["status"] == "unavailable"

    # Net value with incentive
    nv = compute_primary_metric("net_value", 50.0, 10, "confirmed", outcome_value_usd=10.0, incentive_cost_usd=1.5)
    assert nv["value"] == 35.0 and nv["status"] == "confirmed"

    # Partial window secondary -> meets_limit is None
    sec_rep = {
        "report_id": "sr_1",
        "metric": "return_rate",
        "numerator": 1,
        "denominator": 20,
        "window_days": 2,
        "reported_on": "2026-02-18",
        "settles_on": None,
    }
    classified = classify_secondary_report(sec_rep, as_of="2026-02-18", expected_window_days=3)
    assert classified["status"] == "partial_window"
    sec_m = compute_secondary_metric(
        "return_rate",
        classified["numerator"],
        classified["denominator"],
        "<=",
        10.0,
        classified["status"],
    )
    assert sec_m["value"] == 5.0
    assert sec_m["status"] == "partial_window"
    assert sec_m["meets_limit"] is None


def test_all_500_scored_requests_cutoff_and_budget_invariants(store: DatasetStore) -> None:
    scored_reqs = load_requests(SCORED_REQUESTS_CSV)
    assert len(scored_reqs) == 500

    for req in scored_reqs:
        as_of = req["as_of"]
        budget = float(req["budget_usd"])
        ev = retrieve_case_evidence(store, req)
        assert ev["campaign_brief"] is not None, f"Missing brief for {req['case_id']}"

        # Strict cutoff check
        for lim in ev["active_ad_limits"].values():
            assert lim["reported_on"] <= as_of
            assert lim["effective_on"] <= as_of
        for d in ev["deliveries"]:
            assert d["delivery_date"] <= as_of
            for rep in d["outcome_reports"].values():
                if rep["reported_on"] is not None:
                    assert rep["reported_on"] <= as_of
            for rep in d["secondary_reports"].values():
                if rep["reported_on"] is not None:
                    assert rep["reported_on"] <= as_of

        # Decision metrics & baseline allocation invariants
        dms = build_decision_metrics(ev, req, include_ineligible=False)
        solved = solve_budget_allocation(dms, ev, req)
        total_alloc = sum(float(a["allocation_usd"]) for a in solved["allocations"])
        unalloc = float(solved["unallocated_budget_usd"])
        assert abs(total_alloc + unalloc - budget) <= 0.011, (
            f"{req['case_id']}: {total_alloc} + {unalloc} != {budget}"
        )

