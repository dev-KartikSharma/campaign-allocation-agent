"""Regression tests for frozen money path, placeholder-arm ban, and 37-sample fidelity."""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path
from typing import Any

CODE_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = CODE_DIR.parent
if str(CODE_DIR) not in sys.path:
    sys.path.insert(0, str(CODE_DIR))

from agent.constraints import parse_question_constraints  # noqa: E402
from agent.creative import CreativeCatalog  # noqa: E402
from agent.guard import is_placeholder_text, validate_plan  # noqa: E402
from agent.llm import LLMCallResult  # noqa: E402
from agent.pipeline import run_batch, run_case  # noqa: E402
from tools.db import DatasetStore, load_requests  # noqa: E402
from tools.evidence import retrieve_case_evidence  # noqa: E402
from tools.metrics import build_decision_metrics  # noqa: E402


def _canon_allocs(raw_json: str) -> list[tuple[str, str, float]]:
    items = json.loads(raw_json)
    return sorted(
        (a["ad_variant_id"], a["scope"]["scope_id"], round(float(a["allocation_usd"]), 2))
        for a in items
    )


def _canon_dm(raw_json: str) -> dict[tuple[str, str], dict[str, Any]]:
    out: dict[tuple[str, str], dict[str, Any]] = {}
    for m in json.loads(raw_json):
        key = (m["ad_variant_id"], m["scope"]["scope_id"])
        p = m["primary"]
        s = m["secondary"]
        out[key] = {
            "primary_name": p["name"],
            "primary_value": round(float(p["value"]), 2) if p["value"] is not None else None,
            "primary_unit": p["unit"],
            "primary_status": p["status"],
            "secondary_name": s["name"],
            "secondary_value": round(float(s["value"]), 2) if s["value"] is not None else None,
            "secondary_unit": s["unit"],
            "secondary_status": s["status"],
            "secondary_operator": s["operator"],
            "secondary_limit": round(float(s["limit"]), 2),
            "meets_limit": s["meets_limit"],
        }
    return out


def test_37_samples_exact_money_match_and_zero_placeholders(tmp_path: Path) -> None:
    reqs = load_requests(REPO_ROOT / "dataset" / "sample_marketing_requests.csv")
    with (REPO_ROOT / "dataset" / "sample_output.csv").open("r", encoding="utf-8", newline="") as f:
        expected_by_id = {r["case_id"]: r for r in csv.DictReader(f)}

    rows = run_batch(
        requests=reqs,
        dataset_dir=REPO_ROOT / "dataset",
        mode="deterministic",
        concurrency=1,
        traces_dir=tmp_path / "traces",
        cache_path=REPO_ROOT / "code" / "cache" / "creative_catalog.json",
    )
    assert len(rows) == 37

    by_id = {r["case_id"]: r for r in rows}
    for cid, exp in expected_by_id.items():
        got = by_id[cid]
        assert _canon_allocs(got["allocations_json"]) == _canon_allocs(exp["allocations_json"]), cid
        assert round(float(got["unallocated_budget_usd"]), 2) == round(
            float(exp["unallocated_budget_usd"]), 2
        ), cid
        assert _canon_dm(got["decision_metrics_json"]) == _canon_dm(
            exp["decision_metrics_json"]
        ), cid

        # Zero placeholder arms anywhere
        for cp in json.loads(got["comparisons_json"]):
            for arm in cp.get("arms") or []:
                assert not is_placeholder_text(arm), f"{cid}: placeholder arm {arm!r}"
            for v in cp.get("varied") or []:
                assert not is_placeholder_text(v), f"{cid}: placeholder varied {v!r}"

    # Verify recall on test-asking samples
    for cid in ("case_01", "case_30", "case_32", "case_33", "case_34", "case_636", "case_637"):
        cmps = json.loads(by_id[cid]["comparisons_json"])
        assert len(cmps) >= 1, f"{cid} missing comparisons_json"
        assert any(c.get("status") == "proposed" for c in cmps), f"{cid} missing proposed comparison"


def test_frozen_money_path_discards_llm_allocation_override(tmp_path: Path) -> None:
    class _OverridingMockLLM:
        provider = "mock"
        model = "mock-1"
        usage_tracker = None

        def complete_json(self, **kwargs: Any) -> tuple[dict[str, Any], LLMCallResult]:
            # Intentionally return bogus/over-budget allocations while returning valid creative/rationale
            payload = {
                "allocations": [
                    {"ad_variant_id": "ad_12", "scope": {"scope_id": "scope_110"}, "allocation_usd": 999}
                ],
                "unallocated_budget_usd": 0,
                "decision_metrics": [],
                "creative_recommendations": [
                    {
                        "ad_variant_id": "ad_13",
                        "element": "video opening",
                        "reference": "00:03–00:04",
                        "proposed_change": "Open with the Order ahead in the app phone shot from 00:03–00:04.",
                        "source_id": "video-segment_02",
                    }
                ],
                "comparisons": [
                    {
                        "status": "analyzed",
                        "comparison_id": "ab-test_01",
                        "arms": ["arm_01", "arm_02"],
                        "varied": ["video vs text"],
                        "held_fixed": ["copy", "CTA", "audience", "placement"],
                        "finding": "arm_01 cost $6/order with 12% uninstalls (failed <=10%); arm_02 cost $9/order with 4% uninstalls (passed).",
                    },
                    {
                        "status": "proposed",
                        "comparison_id": None,
                        "arms": ["ad_13 original opening", "ad_13 opening with 00:03–00:04 phone shot"],
                        "varied": ["opening video scene (00:03–00:04 moved first)"],
                        "held_fixed": ["Seattle audience", "copy", "CTA", "offer"],
                        "decision_rule": "Switch if cost per fulfilled order drops while uninstalls stay <= 10%.",
                    },
                ],
                "evidence_refs": [
                    {"source_id": "case_01", "detail": "Budget $180, uninstall limit <= 10%."},
                    {"source_id": "scope_110", "detail": "Eligible Boston placement."},
                    {"source_id": "scope_29", "detail": "Eligible Seattle placement ($110 cap)."},
                    {"source_id": "ab-test_01", "detail": "Completed Boston video vs text test."},
                    {"source_id": "video-segment_02", "detail": "Phone shot at 00:03–00:04."},
                ],
                "rationale": "Funded Boston text ($55) and Seattle video ($110), leaving $15 unallocated. What would change the plan: if Seattle text settles <= 10% uninstalls and beats $6/order, shift spend.",
            }
            return payload, LLMCallResult(
                text=json.dumps(payload),
                provider="mock",
                model="mock-1",
                input_tokens=100,
                output_tokens=100,
                cost_usd=0.0,
                latency_ms=10,
            )

    reqs = load_requests(REPO_ROOT / "dataset" / "sample_marketing_requests.csv")
    case_01 = next(r for r in reqs if r["case_id"] == "case_01")
    traces_dir = tmp_path / "traces"
    catalog = CreativeCatalog(
        dataset_dir=REPO_ROOT / "dataset",
        cache_path=REPO_ROOT / "code" / "cache" / "creative_catalog.json",
    )
    with DatasetStore(REPO_ROOT / "dataset") as store:
        row = run_case(
            store=store,
            request=case_01,
            creative_catalog=catalog,
            mode="llm",
            llm_client=_OverridingMockLLM(),  # type: ignore[arg-type]
            use_vision=False,
            traces_dir=traces_dir,
        )

    # Exact baseline allocations must be preserved (NOT 999)
    assert _canon_allocs(row["allocations_json"]) == [
        ("ad_12", "scope_110", 55.0),
        ("ad_13", "scope_29", 110.0),
    ]
    assert float(row["unallocated_budget_usd"]) == 15.0

    # Trace must log llm_allocation_override_discarded
    trace = json.loads((traces_dir / "case_01.json").read_text(encoding="utf-8"))
    assert "llm_allocation_override_discarded" in trace
    assert trace["fallback_used"] is False


def test_guard_rejects_placeholder_arms() -> None:
    reqs = load_requests(REPO_ROOT / "dataset" / "sample_marketing_requests.csv")
    case_01 = next(r for r in reqs if r["case_id"] == "case_01")
    with DatasetStore(REPO_ROOT / "dataset") as store:
        ev = retrieve_case_evidence(store, case_01)
        dm = build_decision_metrics(ev, case_01)
        constraints = parse_question_constraints(case_01, evidence=ev)

    bad_plan = {
        "allocations": [
            {"ad_variant_id": "ad_12", "scope": {"scope_id": "scope_110"}, "allocation_usd": 55},
            {"ad_variant_id": "ad_13", "scope": {"scope_id": "scope_29"}, "allocation_usd": 110},
        ],
        "unallocated_budget_usd": 15,
        "decision_metrics": [],
        "creative_recommendations": [],
        "comparisons": [
            {
                "status": "analyzed",
                "comparison_id": "ab-test_01",
                "arms": ["arm_01", "arm_02"],
                "varied": ["video vs text"],
                "held_fixed": ["copy", "audience"],
                "finding": "Text passed at 4%, video failed at 12%.",
            },
            {
                "status": "proposed",
                "comparison_id": None,
                "arms": ["current control creative", "proposed test variant"],
                "varied": ["single isolated creative element"],
                "held_fixed": ["audience"],
                "decision_rule": "Switch if better.",
            },
        ],
        "evidence_refs": [{"source_id": "case_01", "detail": "Budget $180."}],
        "rationale": "Test rationale.",
    }
    ok, errs = validate_plan(bad_plan, ev, case_01, dm, constraints)
    assert not ok
    assert any("generic placeholder" in e for e in errs)
