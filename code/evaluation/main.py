#!/usr/bin/env python3
"""Standalone Evaluator CLI for HackerRank Orchestrate · December 2026.

Evaluates a generated `output.csv` against a requests CSV (`marketing_requests.csv`
or `sample_marketing_requests.csv`) and the SQLite databases + briefs + media in
`dataset/`.

Produces:
- A structured markdown report (`evaluation.md`) with an overall summary and
  exactly ONE verdict per `case_id` covering Evidence, Reasoning, and Decision.
- Optional JSON summary (`--json-summary`) for programmatic inspection.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import re
import sqlite3
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Optional

EXPECTED_HEADER = [
    "case_id",
    "allocations_json",
    "unallocated_budget_usd",
    "decision_metrics_json",
    "creative_recommendations_json",
    "comparisons_json",
    "evidence_refs_json",
    "rationale",
]

JSON_COLUMNS = [
    "allocations_json",
    "decision_metrics_json",
    "creative_recommendations_json",
    "comparisons_json",
    "evidence_refs_json",
]

VALID_PRIMARY_STATUSES = {
    "confirmed",
    "pending",
    "unavailable",
    "partial_window",
    "projected",
}
VALID_SECONDARY_STATUSES = {
    "confirmed",
    "pending",
    "unavailable",
    "partial_window",
    "projected",
}

TEST_PRICE_RE = re.compile(
    r"(\$\d+(?:\.\d+)?\s+(?:of\s+media\s+)?(?:for\s+each|per)\s+arm|per-arm\s+(?:cost|spend|media)|one-time\s+fee|flat\s+fee)",
    re.IGNORECASE,
)

SINGLE_FULL_BLOCK_RE = re.compile(
    r"(no\s+partial\s+blocks?|at\s+most\s+one\s+(?:complete|full)\s+(?:block|booking|reservation)|book\s+just\s+one|reserve\s+only\s+one|fixed\s+(?:media\s+)?(?:bookings?|reservations?))",
    re.IGNORECASE,
)

MIN_OUTCOMES_RE = re.compile(
    r"require\s+at\s+least\s+(\d+)\s+confirmed",
    re.IGNORECASE,
)

TIMESTAMP_RANGE_RE = re.compile(
    r"(\d{1,2}:\d{2}(?:\.\d+)?)\s*[–—\-]\s*(\d{1,2}:\d{2}(?:\.\d+)?)"
)

PLACEHOLDER_ARM_RE = re.compile(
    r"^(?:"
    r"current\s+control|"
    r"proposed\s+test\s+variant|"
    r"control\s+arm|"
    r"test\s+arm|"
    r"treatment(?:\s+arm)?|"
    r"variant\s+[ab12]|"
    r"arm\s+[ab]|"
    r"baseline(?:\s+control)?|"
    r"new\s+variant|"
    r"single\s+isolated\s+creative\s+element|"
    r"isolated\s+creative\s+(?:change|element)"
    r")$",
    re.IGNORECASE,
)


@dataclass
class CheckResult:
    rubric: str  # "format", "evidence", "reasoning", "decision"
    severity: str  # "FAIL" or "WARN"
    code: str
    message: str


@dataclass
class CaseVerdict:
    case_id: str
    campaign_id: str
    as_of: str
    format_grade: str = "PASS"
    evidence_grade: str = "PASS"
    reasoning_grade: str = "PASS"
    decision_grade: str = "PASS"
    overall: str = "PASS"
    issues: list[CheckResult] = field(default_factory=list)
    steps: list[str] = field(default_factory=list)
    summary_reason: str = ""

    def add_issue(self, rubric: str, severity: str, code: str, message: str) -> None:
        self.issues.append(CheckResult(rubric=rubric, severity=severity, code=code, message=message))

    def finalize(self) -> None:
        by_rubric: dict[str, list[CheckResult]] = defaultdict(list)
        for iss in self.issues:
            by_rubric[iss.rubric].append(iss)

        def _grade(r: str) -> str:
            items = by_rubric.get(r, [])
            if any(i.severity == "FAIL" for i in items):
                return "FAIL"
            if any(i.severity == "WARN" for i in items):
                return "WARN"
            return "PASS"

        self.format_grade = _grade("format")
        self.evidence_grade = _grade("evidence")
        self.reasoning_grade = _grade("reasoning")
        self.decision_grade = _grade("decision")

        grades = [self.format_grade, self.evidence_grade, self.reasoning_grade, self.decision_grade]
        if "FAIL" in grades:
            self.overall = "FAIL"
        elif "WARN" in grades:
            self.overall = "WARN"
        else:
            self.overall = "PASS"

        fails = [i for i in self.issues if i.severity == "FAIL"]
        warns = [i for i in self.issues if i.severity == "WARN"]
        if fails:
            self.summary_reason = "; ".join(f"[{i.rubric}:{i.code}] {i.message}" for i in fails[:4])
            if len(fails) > 4:
                self.summary_reason += f" (+{len(fails) - 4} more failures)"
        elif warns:
            self.summary_reason = "All hard checks passed; warnings: " + "; ".join(
                f"[{i.rubric}:{i.code}] {i.message}" for i in warns[:3]
            )
        else:
            self.summary_reason = (
                "All contract, evidence cutoff, metric/comparison reasoning, and budget/limit decision checks passed."
            )


class DatasetIndex:
    """In-memory index over the 8 SQLite DBs, campaign briefs, and media files."""

    def __init__(self, dataset_dir: Path) -> None:
        self.dataset_dir = dataset_dir
        self.ads: dict[str, dict[str, Any]] = {}
        self.scopes: dict[str, dict[str, Any]] = {}
        self.scopes_by_case: dict[str, list[dict[str, Any]]] = defaultdict(list)
        self.deliveries: dict[str, dict[str, Any]] = {}
        self.deliveries_by_scope: dict[str, list[dict[str, Any]]] = defaultdict(list)
        self.deliveries_by_scope_ad: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
        self.outcome_reports: dict[str, dict[str, Any]] = {}
        self.outcome_by_delivery_event: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
        self.secondary_reports: dict[str, dict[str, Any]] = {}
        self.secondary_by_delivery_metric: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
        self.ad_limits: dict[str, dict[str, Any]] = {}
        self.ad_limits_by_scope_ad: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
        self.ab_tests_by_id: dict[str, list[dict[str, Any]]] = defaultdict(list)
        self.ab_tests_by_delivery: dict[str, set[str]] = defaultdict(set)
        self.video_segments: dict[str, dict[str, Any]] = {}
        self.video_segments_by_delivery: dict[str, list[dict[str, Any]]] = defaultdict(list)
        self.campaign_brief_ids: set[str] = set()
        self.media_paths: set[str] = set()
        self._load_all()

    def _query(self, db_name: str, sql: str) -> list[dict[str, Any]]:
        db_path = self.dataset_dir / db_name
        con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
        con.row_factory = sqlite3.Row
        try:
            rows = [dict(r) for r in con.execute(sql).fetchall()]
        finally:
            con.close()
        return rows

    def _load_all(self) -> None:
        for r in self._query("ads.sqlite", "SELECT * FROM ads"):
            self.ads[r["ad_id"]] = r
            if r.get("campaign_id"):
                self.campaign_brief_ids.add(r["campaign_id"])
            if r.get("media_path"):
                raw_mp = r["media_path"]
                self.media_paths.add(raw_mp)
                for part in raw_mp.splitlines():
                    p = part.strip()
                    if p:
                        self.media_paths.add(p)
                        self.media_paths.add(Path(p).name)

        for r in self._query("case_scopes.sqlite", "SELECT * FROM case_scopes"):
            self.scopes[r["scope_id"]] = r
            if r.get("case_id"):
                self.scopes_by_case[r["case_id"]].append(r)

        for r in self._query("delivery_report.sqlite", "SELECT * FROM delivery_report"):
            self.deliveries[r["delivery_id"]] = r
            self.deliveries_by_scope[r["scope_id"]].append(r)
            self.deliveries_by_scope_ad[(r["scope_id"], r["ad_id"])].append(r)

        for r in self._query("outcome_reports.sqlite", "SELECT * FROM outcome_reports"):
            self.outcome_reports[r["report_id"]] = r
            if r.get("stage") == "outcome":
                self.outcome_by_delivery_event[(r["delivery_id"], r["event"])].append(r)

        for r in self._query("secondary_reports.sqlite", "SELECT * FROM secondary_reports"):
            self.secondary_reports[r["report_id"]] = r
            self.secondary_by_delivery_metric[(r["delivery_id"], r["metric"])].append(r)

        for r in self._query("ad_limits.sqlite", "SELECT * FROM ad_limits"):
            self.ad_limits[r["limit_id"]] = r
            self.ad_limits_by_scope_ad[(r["scope_id"], r["ad_id"])].append(r)

        for r in self._query("ab_tests.sqlite", "SELECT * FROM ab_tests"):
            self.ab_tests_by_id[r["comparison_id"]].append(r)
            if r.get("delivery_id"):
                self.ab_tests_by_delivery[r["delivery_id"]].add(r["comparison_id"])

        for r in self._query("video_segment_metrics.sqlite", "SELECT * FROM video_segment_metrics"):
            self.video_segments[r["segment_report_id"]] = r
            if r.get("delivery_id"):
                self.video_segments_by_delivery[r["delivery_id"]].append(r)

        briefs_dir = self.dataset_dir / "campaign_briefs"
        if briefs_dir.is_dir():
            for p in briefs_dir.glob("*.md"):
                self.campaign_brief_ids.add(p.name)
                self.campaign_brief_ids.add(p.stem)
                self.campaign_brief_ids.add(f"campaign_briefs/{p.name}")

        media_dir = self.dataset_dir / "media"
        if media_dir.is_dir():
            for p in media_dir.rglob("*"):
                if p.is_file():
                    rel = p.relative_to(self.dataset_dir).as_posix()
                    self.media_paths.add(rel)
                    self.media_paths.add(p.name)

    def get_applicable_ad_limit(self, scope_id: str, ad_id: str, as_of: str) -> Optional[dict[str, Any]]:
        rows = self.ad_limits_by_scope_ad.get((scope_id, ad_id), [])
        applicable = [
            r
            for r in rows
            if (r.get("reported_on") is None or r["reported_on"] <= as_of)
            and (r.get("effective_on") is None or r["effective_on"] <= as_of)
        ]
        if not applicable:
            return None
        applicable.sort(
            key=lambda r: (
                r.get("effective_on") or "",
                r.get("reported_on") or "",
                _numeric_id_key(r["limit_id"]),
            )
        )
        return applicable[-1]

    def get_latest_outcome_report(
        self, delivery_id: str, event: str, as_of: str
    ) -> Optional[dict[str, Any]]:
        rows = self.outcome_by_delivery_event.get((delivery_id, event), [])
        applicable = [r for r in rows if r.get("reported_on") and r["reported_on"] <= as_of]
        if not applicable:
            return None
        applicable.sort(key=lambda r: (r["reported_on"], _numeric_id_key(r["report_id"])))
        return applicable[-1]

    def get_latest_secondary_report(
        self, delivery_id: str, metric: str, as_of: str
    ) -> Optional[dict[str, Any]]:
        rows = self.secondary_by_delivery_metric.get((delivery_id, metric), [])
        applicable = [r for r in rows if r.get("reported_on") and r["reported_on"] <= as_of]
        if not applicable:
            return None
        applicable.sort(key=lambda r: (r["reported_on"], _numeric_id_key(r["report_id"])))
        return applicable[-1]

    def recompute_pair_metrics(
        self,
        scope_id: str,
        ad_id: str,
        req: dict[str, str],
    ) -> dict[str, Any]:
        as_of = req["as_of"]
        objective = req["objective"]
        success_event = req["success_event"]
        sec_metric = req["secondary_metric"]
        sec_op = req["secondary_operator"]
        sec_limit = float(req["secondary_limit_pct"])
        outcome_val = _parse_optional_float(req.get("outcome_value_usd"))
        incentive_cost = _parse_optional_float(req.get("incentive_cost_usd")) or 0.0

        deliveries = [
            d
            for d in self.deliveries_by_scope_ad.get((scope_id, ad_id), [])
            if d.get("delivery_date") and d["delivery_date"] <= as_of
        ]
        if not deliveries:
            return {"found": False}

        total_spend = sum(float(d["spend_usd"]) for d in deliveries)
        out_reports = []
        sec_reports = []
        for d in deliveries:
            rep_o = self.get_latest_outcome_report(d["delivery_id"], success_event, as_of)
            if rep_o is not None:
                out_reports.append(rep_o)
            rep_s = self.get_latest_secondary_report(d["delivery_id"], sec_metric, as_of)
            if rep_s is not None:
                sec_reports.append(rep_s)

        # Primary status & value
        if len(out_reports) < len(deliveries):
            has_future = any(
                any(
                    r["reported_on"] > as_of
                    for r in self.outcome_by_delivery_event.get((d["delivery_id"], success_event), [])
                )
                for d in deliveries
            )
            prim_status = "pending" if has_future else "unavailable"
            prim_val = None
            total_outcomes = None
        elif any(r["count"] is None or (r.get("settles_on") and r["settles_on"] > as_of) for r in out_reports):
            prim_status = "pending"
            prim_val = None
            total_outcomes = None
        else:
            total_outcomes = sum(int(r["count"]) for r in out_reports)
            if objective == "cost_per_outcome":
                if total_outcomes == 0:
                    prim_status = "unavailable"
                    prim_val = None
                else:
                    prim_status = "confirmed"
                    prim_val = total_spend / total_outcomes
            elif objective == "max_confirmed_outcomes":
                prim_status = "confirmed"
                prim_val = float(total_outcomes)
            elif objective == "net_value":
                prim_status = "confirmed"
                if outcome_val is not None:
                    prim_val = total_outcomes * (outcome_val - incentive_cost) - total_spend
                else:
                    prim_val = None
            else:
                prim_status = "confirmed"
                prim_val = None

        # Secondary status & value
        if len(sec_reports) < len(deliveries):
            has_future = any(
                any(
                    r["reported_on"] > as_of
                    for r in self.secondary_by_delivery_metric.get((d["delivery_id"], sec_metric), [])
                )
                for d in deliveries
            )
            sec_status = "pending" if has_future else "unavailable"
            sec_val = None
            meets_limit = None
        elif any(r["numerator"] is None or (r.get("settles_on") and r["settles_on"] > as_of) for r in sec_reports):
            sec_status = "pending"
            sec_val = None
            meets_limit = None
        else:
            tot_num = sum(int(r["numerator"]) for r in sec_reports)
            tot_den = sum(int(r["denominator"]) for r in sec_reports)
            if tot_den <= 0:
                sec_status = "unavailable"
                sec_val = None
                meets_limit = None
            else:
                sec_status = "confirmed"
                sec_val = 100.0 * tot_num / tot_den
                if sec_op == "<=":
                    meets_limit = sec_val <= sec_limit + 1e-9
                elif sec_op == ">=":
                    meets_limit = sec_val >= sec_limit - 1e-9
                else:
                    meets_limit = None

        return {
            "found": True,
            "deliveries": deliveries,
            "spend_usd": total_spend,
            "qualifying_outcomes": total_outcomes,
            "primary_status": prim_status,
            "primary_value": prim_val,
            "secondary_status": sec_status,
            "secondary_value": sec_val,
            "meets_limit": meets_limit,
        }


def _numeric_id_key(item_id: str) -> tuple[str, int]:
    m = re.search(r"(\d+)$", item_id or "")
    if m:
        return (item_id[: m.start()], int(m.group(1)))
    return (item_id or "", -1)


def _parse_optional_float(val: Optional[str]) -> Optional[float]:
    if val is None:
        return None
    s = str(val).strip()
    if not s:
        return None
    return float(s)


def _is_number(x: Any) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool) and not math.isnan(x) and not math.isinf(x)


def _close(a: float, b: float, abs_tol: float = 0.05, rel_tol: float = 0.01) -> bool:
    return math.isclose(a, b, rel_tol=rel_tol, abs_tol=abs_tol)


def _format_ms(ms: int) -> str:
    sec = ms / 1000.0
    mins = int(sec // 60)
    rem = sec - mins * 60
    if abs(rem - round(rem)) < 1e-6:
        return f"{mins:02d}:{int(round(rem)):02d}"
    return f"{mins:02d}:{rem:04.1f}"


def _delivery_belongs_to_case_or_peer(
    delivery: dict[str, Any],
    case_id: str,
    campaign_id: str,
    db: DatasetIndex,
) -> Optional[str]:
    """Return an ownership error string if delivery belongs to another case or campaign."""
    sc = db.scopes.get(delivery.get("scope_id", ""))
    if sc is not None and sc.get("case_id") not in (case_id, None):
        return f"belongs to scope {sc['scope_id']} of {sc['case_id']}, not {case_id}"
    ad = db.ads.get(delivery.get("ad_id", ""))
    if ad is not None and ad.get("campaign_id") != campaign_id:
        return f"belongs to ad {ad['ad_id']} of {ad['campaign_id']}, not {campaign_id}"
    return None


def _check_source_id(
    source_id: str,
    case_id: str,
    campaign_id: str,
    as_of: str,
    db: DatasetIndex,
) -> tuple[bool, Optional[str], Optional[str]]:
    """Validate that source_id exists, respects ownership, and respects as_of cutoff.

    Returns (exists_ok, ownership_violation_msg_or_None, cutoff_violation_msg_or_None).
    """
    if not source_id or not isinstance(source_id, str):
        return False, None, None

    if source_id == case_id or source_id == campaign_id or source_id in db.campaign_brief_ids:
        return True, None, None

    if source_id in db.scopes:
        sc = db.scopes[source_id]
        if sc.get("case_id") not in (case_id, None):
            return True, f"scope {source_id} belongs to {sc['case_id']}, not {case_id}", None
        return True, None, None

    if source_id in db.ads:
        ad = db.ads[source_id]
        if ad.get("campaign_id") != campaign_id:
            return True, f"ad {source_id} belongs to {ad['campaign_id']}, not {campaign_id}", None
        return True, None, None

    if source_id in db.deliveries:
        d = db.deliveries[source_id]
        own_err = _delivery_belongs_to_case_or_peer(d, case_id, campaign_id, db)
        if own_err:
            return True, f"delivery {source_id} {own_err}", None
        if d.get("delivery_date") and d["delivery_date"] > as_of:
            return True, None, f"delivery {source_id} delivery_date={d['delivery_date']} > as_of={as_of}"
        return True, None, None

    if source_id in db.outcome_reports:
        r = db.outcome_reports[source_id]
        d = db.deliveries.get(r.get("delivery_id", ""))
        if d is not None:
            own_err = _delivery_belongs_to_case_or_peer(d, case_id, campaign_id, db)
            if own_err:
                return True, f"outcome report {source_id} {own_err}", None
        if r.get("reported_on") and r["reported_on"] > as_of:
            return True, None, f"outcome report {source_id} reported_on={r['reported_on']} > as_of={as_of}"
        return True, None, None

    if source_id in db.secondary_reports:
        r = db.secondary_reports[source_id]
        d = db.deliveries.get(r.get("delivery_id", ""))
        if d is not None:
            own_err = _delivery_belongs_to_case_or_peer(d, case_id, campaign_id, db)
            if own_err:
                return True, f"secondary report {source_id} {own_err}", None
        if r.get("reported_on") and r["reported_on"] > as_of:
            return True, None, f"secondary report {source_id} reported_on={r['reported_on']} > as_of={as_of}"
        return True, None, None

    if source_id in db.ad_limits:
        r = db.ad_limits[source_id]
        sc = db.scopes.get(r.get("scope_id", ""))
        if sc is not None and sc.get("case_id") not in (case_id, None):
            return True, f"ad limit {source_id} belongs to {sc['case_id']}, not {case_id}", None
        ad = db.ads.get(r.get("ad_id", ""))
        if ad is not None and ad.get("campaign_id") != campaign_id:
            return True, f"ad limit {source_id} belongs to {ad['campaign_id']}, not {campaign_id}", None
        if r.get("reported_on") and r["reported_on"] > as_of:
            return True, None, f"ad limit {source_id} reported_on={r['reported_on']} > as_of={as_of}"
        return True, None, None

    if source_id in db.ab_tests_by_id:
        rows = db.ab_tests_by_id[source_id]
        for r in rows:
            d = db.deliveries.get(r.get("delivery_id", ""))
            if d is not None:
                own_err = _delivery_belongs_to_case_or_peer(d, case_id, campaign_id, db)
                if own_err:
                    return True, f"ab_test {source_id} {own_err}", None
        if all(r.get("reported_on") and r["reported_on"] > as_of for r in rows):
            return True, None, f"ab_test {source_id} reported_on > as_of={as_of}"
        return True, None, None

    if source_id in db.video_segments:
        r = db.video_segments[source_id]
        d = db.deliveries.get(r.get("delivery_id", ""))
        if d is not None:
            own_err = _delivery_belongs_to_case_or_peer(d, case_id, campaign_id, db)
            if own_err:
                return True, f"video segment {source_id} {own_err}", None
        if r.get("reported_on") and r["reported_on"] > as_of:
            return True, None, f"video segment {source_id} reported_on={r['reported_on']} > as_of={as_of}"
        return True, None, None

    if source_id in db.media_paths:
        return True, None, None

    return False, None, None


def _is_strictly_better(objective: str, val_a: float, val_b: float) -> bool:
    """Return True if val_a is strictly better than val_b for the client's objective."""
    if objective == "cost_per_outcome":
        return val_a < val_b - 1e-4
    # max_confirmed_outcomes or net_value: higher is better
    return val_a > val_b + 1e-4


def evaluate_case(
    req: dict[str, str],
    row: Optional[dict[str, str]],
    db: DatasetIndex,
) -> CaseVerdict:
    case_id = req["case_id"]
    campaign_id = req["campaign_id"]
    as_of = req["as_of"]
    budget_usd = float(req["budget_usd"])
    objective = req["objective"]
    sec_op = req["secondary_operator"]
    sec_limit = float(req["secondary_limit_pct"])
    question = req.get("question") or ""
    verdict = CaseVerdict(case_id=case_id, campaign_id=campaign_id, as_of=as_of)

    if row is None:
        verdict.add_issue("format", "FAIL", "MISSING_ROW", f"Missing output row for {case_id}")
        verdict.steps.append("Output row absent from CSV.")
        verdict.finalize()
        return verdict

    # --- 1. Format / Contract checks ---
    parsed_json: dict[str, list[dict[str, Any]]] = {}
    for col in JSON_COLUMNS:
        raw = row.get(col, "")
        if "\n" in raw or "\r" in raw:
            verdict.add_issue("format", "FAIL", "MULTILINE_JSON", f"{col} contains raw newline characters")
        try:
            val = json.loads(raw)
        except Exception as exc:
            verdict.add_issue("format", "FAIL", "INVALID_JSON", f"{col} failed JSON parse: {exc}")
            parsed_json[col] = []
            continue
        if not isinstance(val, list) or not all(isinstance(item, dict) for item in val):
            verdict.add_issue("format", "FAIL", "JSON_NOT_OBJECT_ARRAY", f"{col} must be a JSON array of objects")
            parsed_json[col] = []
            continue
        parsed_json[col] = val

    unalloc_raw = (row.get("unallocated_budget_usd") or "").strip()
    try:
        unallocated_usd = float(unalloc_raw)
        if math.isnan(unallocated_usd) or math.isinf(unallocated_usd) or unallocated_usd < -1e-6:
            verdict.add_issue("format", "FAIL", "INVALID_UNALLOCATED", f"Invalid unallocated_budget_usd={unalloc_raw!r}")
            unallocated_usd = 0.0
    except ValueError:
        verdict.add_issue("format", "FAIL", "INVALID_UNALLOCATED", f"Non-numeric unallocated_budget_usd={unalloc_raw!r}")
        unallocated_usd = 0.0

    rationale = (row.get("rationale") or "").strip()
    if not rationale:
        verdict.add_issue("format", "FAIL", "EMPTY_RATIONALE", "rationale is empty")

    allocs = parsed_json["allocations_json"]
    dms = parsed_json["decision_metrics_json"]
    crs = parsed_json["creative_recommendations_json"]
    cmps = parsed_json["comparisons_json"]
    refs = parsed_json["evidence_refs_json"]

    verdict.steps.append(
        f"Parsed {len(allocs)} allocation(s), {len(dms)} decision metric(s), "
        f"{len(crs)} creative rec(s), {len(cmps)} comparison(s), {len(refs)} evidence ref(s)."
    )

    # --- 2. Evidence checks ---
    if not refs:
        verdict.add_issue("evidence", "FAIL", "NO_EVIDENCE_REFS", "evidence_refs_json is empty")

    valid_ref_count = 0
    cited_source_ids: set[str] = set()
    for idx, rf in enumerate(refs):
        sid = rf.get("source_id")
        detail = rf.get("detail")
        if not sid or not isinstance(sid, str):
            verdict.add_issue("evidence", "FAIL", "MISSING_SOURCE_ID", f"evidence_refs[{idx}] missing source_id")
            continue
        if not detail or not isinstance(detail, str):
            verdict.add_issue("evidence", "WARN", "MISSING_DETAIL", f"evidence_refs[{idx}] ({sid}) missing detail")
        exists_ok, own_err, cutoff_err = _check_source_id(sid, case_id, campaign_id, as_of, db)
        if not exists_ok:
            verdict.add_issue("evidence", "FAIL", "UNKNOWN_SOURCE_ID", f"source_id={sid!r} not found in dataset")
        elif own_err:
            verdict.add_issue("evidence", "FAIL", "OWNERSHIP_VIOLATION", own_err)
        elif cutoff_err:
            verdict.add_issue("evidence", "FAIL", "CUTOFF_VIOLATION", cutoff_err)
        else:
            valid_ref_count += 1
            cited_source_ids.add(sid)

    if refs and not (
        case_id in cited_source_ids
        or campaign_id in cited_source_ids
        or any(s in db.campaign_brief_ids for s in cited_source_ids)
    ):
        verdict.add_issue(
            "evidence",
            "WARN",
            "MISSING_CASE_OR_BRIEF_REF",
            f"evidence_refs_json cites neither {case_id} nor {campaign_id}/campaign brief",
        )

    verdict.steps.append(f"Verified {valid_ref_count}/{len(refs)} evidence references against DBs, ownership, and as_of={as_of}.")

    # --- 3. Reasoning checks ---
    if not dms:
        verdict.add_issue("reasoning", "WARN", "NO_DECISION_METRICS", "decision_metrics_json is empty")

    recomputed_cache: dict[tuple[str, str], dict[str, Any]] = {}
    dm_index: dict[tuple[str, str], dict[str, Any]] = {}

    for idx, dm in enumerate(dms):
        ad_id = dm.get("ad_variant_id")
        scope_obj = dm.get("scope")
        scope_id = scope_obj.get("scope_id") if isinstance(scope_obj, dict) else None
        if not ad_id or ad_id not in db.ads:
            verdict.add_issue("evidence", "FAIL", "INVALID_DM_AD", f"decision_metrics[{idx}] unknown ad_variant_id={ad_id!r}")
            continue
        if not scope_id or scope_id not in db.scopes:
            verdict.add_issue("evidence", "FAIL", "INVALID_DM_SCOPE", f"decision_metrics[{idx}] unknown scope_id={scope_id!r}")
            continue

        dm_index[(scope_id, ad_id)] = dm
        prim = dm.get("primary")
        sec = dm.get("secondary")
        if not isinstance(prim, dict) or not isinstance(sec, dict):
            verdict.add_issue("format", "FAIL", "DM_MISSING_PRIMARY_OR_SECONDARY", f"decision_metrics[{idx}] missing primary/secondary object")
            continue

        p_status = prim.get("status")
        p_val = prim.get("value")
        s_status = sec.get("status")
        s_val = sec.get("value")
        s_meets = sec.get("meets_limit")
        s_op = sec.get("operator")
        s_lim = sec.get("limit")

        if p_status not in VALID_PRIMARY_STATUSES:
            verdict.add_issue("format", "FAIL", "INVALID_PRIMARY_STATUS", f"({ad_id},{scope_id}) invalid primary status={p_status!r}")
        if s_status not in VALID_SECONDARY_STATUSES:
            verdict.add_issue("format", "FAIL", "INVALID_SECONDARY_STATUS", f"({ad_id},{scope_id}) invalid secondary status={s_status!r}")

        if p_status in ("pending", "unavailable") and p_val is not None:
            verdict.add_issue("format", "FAIL", "NULL_SEMANTICS_PRIMARY", f"({ad_id},{scope_id}) primary status={p_status} must have value=null, got {p_val!r}")
        if p_status == "confirmed" and not _is_number(p_val):
            verdict.add_issue("format", "FAIL", "CONFIRMED_PRIMARY_NULL", f"({ad_id},{scope_id}) primary status=confirmed must have numeric value, got {p_val!r}")

        if s_status in ("pending", "unavailable"):
            if s_val is not None:
                verdict.add_issue("format", "FAIL", "NULL_SEMANTICS_SECONDARY", f"({ad_id},{scope_id}) secondary status={s_status} must have value=null, got {s_val!r}")
            if s_meets is not None:
                verdict.add_issue("format", "FAIL", "NULL_SEMANTICS_MEETS", f"({ad_id},{scope_id}) secondary status={s_status} must have meets_limit=null, got {s_meets!r}")
        elif s_status == "confirmed":
            if not _is_number(s_val):
                verdict.add_issue("format", "FAIL", "CONFIRMED_SECONDARY_NULL", f"({ad_id},{scope_id}) secondary status=confirmed must have numeric value")
            if not isinstance(s_meets, bool):
                verdict.add_issue("format", "FAIL", "CONFIRMED_MEETS_NOT_BOOL", f"({ad_id},{scope_id}) secondary status=confirmed must have boolean meets_limit")

        if s_op != sec_op:
            verdict.add_issue("reasoning", "FAIL", "SECONDARY_OP_MISMATCH", f"({ad_id},{scope_id}) secondary operator={s_op!r} != expected {sec_op!r}")
        if not _is_number(s_lim) or not _close(float(s_lim), sec_limit, abs_tol=1e-4, rel_tol=1e-4):
            verdict.add_issue("reasoning", "FAIL", "SECONDARY_LIMIT_MISMATCH", f"({ad_id},{scope_id}) secondary limit={s_lim!r} != expected {sec_limit}")

        rec = db.recompute_pair_metrics(scope_id, ad_id, req)
        recomputed_cache[(scope_id, ad_id)] = rec
        if not rec["found"]:
            if p_status != "projected":
                verdict.add_issue("evidence", "FAIL", "NO_DELIVERY_FOR_DM", f"No delivery <= as_of found for ({ad_id},{scope_id})")
            continue

        # Check optional spend_usd & qualifying_outcomes if present
        if "spend_usd" in dm and dm["spend_usd"] is not None:
            if not _is_number(dm["spend_usd"]) or not _close(float(dm["spend_usd"]), rec["spend_usd"], abs_tol=0.05, rel_tol=0.01):
                verdict.add_issue(
                    "reasoning",
                    "FAIL",
                    "SPEND_MISMATCH",
                    f"({ad_id},{scope_id}) spend_usd={dm['spend_usd']} != recomputed {rec['spend_usd']:.2f}",
                )
        if "qualifying_outcomes" in dm and dm["qualifying_outcomes"] is not None and rec["qualifying_outcomes"] is not None:
            if not _is_number(dm["qualifying_outcomes"]) or int(round(float(dm["qualifying_outcomes"]))) != int(rec["qualifying_outcomes"]):
                verdict.add_issue(
                    "reasoning",
                    "FAIL",
                    "OUTCOMES_MISMATCH",
                    f"({ad_id},{scope_id}) qualifying_outcomes={dm['qualifying_outcomes']} != recomputed {rec['qualifying_outcomes']}",
                )

        if p_status not in ("partial_window", "projected"):
            if p_status != rec["primary_status"]:
                verdict.add_issue(
                    "reasoning",
                    "FAIL",
                    "PRIMARY_STATUS_MISMATCH",
                    f"({ad_id},{scope_id}) primary status={p_status!r} != recomputed {rec['primary_status']!r}",
                )
            elif p_status == "confirmed" and rec["primary_value"] is not None and _is_number(p_val):
                if not _close(float(p_val), float(rec["primary_value"]), abs_tol=0.06, rel_tol=0.015):
                    verdict.add_issue(
                        "reasoning",
                        "FAIL",
                        "PRIMARY_VALUE_MISMATCH",
                        f"({ad_id},{scope_id}) primary value={p_val} != recomputed {rec['primary_value']:.4f}",
                    )

        if s_status not in ("partial_window", "projected"):
            if s_status != rec["secondary_status"]:
                verdict.add_issue(
                    "reasoning",
                    "FAIL",
                    "SECONDARY_STATUS_MISMATCH",
                    f"({ad_id},{scope_id}) secondary status={s_status!r} != recomputed {rec['secondary_status']!r}",
                )
            elif s_status == "confirmed" and rec["secondary_value"] is not None and _is_number(s_val):
                if not _close(float(s_val), float(rec["secondary_value"]), abs_tol=0.06, rel_tol=0.015):
                    verdict.add_issue(
                        "reasoning",
                        "FAIL",
                        "SECONDARY_VALUE_MISMATCH",
                        f"({ad_id},{scope_id}) secondary value={s_val} != recomputed {rec['secondary_value']:.4f}",
                    )
                if s_meets != rec["meets_limit"]:
                    verdict.add_issue(
                        "reasoning",
                        "FAIL",
                        "MEETS_LIMIT_MISMATCH",
                        f"({ad_id},{scope_id}) meets_limit={s_meets} != recomputed {rec['meets_limit']}",
                    )

    # 3b. comparisons_json
    has_test_price_in_q = bool(TEST_PRICE_RE.search(question))
    decision_deadline = (req.get("decision_deadline") or "").strip()
    analyzed_comp_ids: set[str] = set()
    for idx, cp in enumerate(cmps):
        status = cp.get("status")
        if status not in ("analyzed", "proposed"):
            verdict.add_issue("format", "FAIL", "INVALID_CMP_STATUS", f"comparisons[{idx}] invalid status={status!r}")
            continue
        for list_field in ("arms", "varied", "held_fixed"):
            lv = cp.get(list_field)
            if not isinstance(lv, list) or not all(isinstance(x, str) and x.strip() for x in lv):
                verdict.add_issue("format", "FAIL", "INVALID_CMP_LIST", f"comparisons[{idx}].{list_field} must be a list of non-empty strings")
            elif list_field in ("arms", "varied"):
                for item in lv:
                    if PLACEHOLDER_ARM_RE.match(item.strip()):
                        verdict.add_issue(
                            "reasoning",
                            "FAIL",
                            "PLACEHOLDER_COMPARISON_ARM",
                            f"comparisons[{idx}].{list_field} contains generic placeholder {item!r}",
                        )

        if status == "analyzed":
            comp_id = cp.get("comparison_id")
            if not comp_id or comp_id not in db.ab_tests_by_id:
                verdict.add_issue("reasoning", "FAIL", "UNKNOWN_COMPARISON_ID", f"comparisons[{idx}] unknown comparison_id={comp_id!r}")
            else:
                analyzed_comp_ids.add(comp_id)
                ab_rows = db.ab_tests_by_id[comp_id]
                if all(r.get("reported_on") and r["reported_on"] > as_of for r in ab_rows):
                    verdict.add_issue("evidence", "FAIL", "AB_TEST_CUTOFF", f"comparison_id={comp_id} reported after as_of={as_of}")
                valid_arms = {r["arm_id"] for r in ab_rows}
                reported_arms = cp.get("arms") or []
                for arm in reported_arms:
                    if arm not in valid_arms and not any(va in arm for va in valid_arms):
                        verdict.add_issue("reasoning", "FAIL", "UNKNOWN_AB_ARM", f"comparisons[{idx}] arm={arm!r} not in {sorted(valid_arms)} for {comp_id}")
            if not (cp.get("finding") and isinstance(cp.get("finding"), str) and cp["finding"].strip()):
                verdict.add_issue("reasoning", "FAIL", "MISSING_CMP_FINDING", f"comparisons[{idx}] analyzed comparison missing finding")
        else:
            if cp.get("comparison_id") is not None:
                verdict.add_issue("format", "FAIL", "PROPOSED_CMP_ID_NOT_NULL", f"comparisons[{idx}] proposed test must have comparison_id=null")
            if not (cp.get("decision_rule") and isinstance(cp.get("decision_rule"), str) and cp["decision_rule"].strip()):
                verdict.add_issue("reasoning", "FAIL", "MISSING_DECISION_RULE", f"comparisons[{idx}] proposed test missing decision_rule")
            est_cost = cp.get("estimated_cost_usd")
            avail_test = cp.get("available_for_test_usd")
            fits_budget = cp.get("fits_budget")
            fits_deadline = cp.get("fits_deadline")
            if has_test_price_in_q and est_cost is None:
                verdict.add_issue(
                    "reasoning",
                    "WARN",
                    "MISSING_TEST_COST_ESTIMATE",
                    f"comparisons[{idx}] request mentions test pricing but proposed test omits estimated_cost_usd",
                )
            if avail_test is not None:
                if not _is_number(avail_test) or not _close(float(avail_test), unallocated_usd, abs_tol=0.05, rel_tol=0.01):
                    verdict.add_issue(
                        "reasoning",
                        "FAIL",
                        "TEST_AVAIL_MISMATCH",
                        f"comparisons[{idx}] available_for_test_usd={avail_test} != unallocated_budget_usd={unallocated_usd}",
                    )
            if est_cost is not None and avail_test is not None and fits_budget is not None:
                expected_fits = float(est_cost) <= float(avail_test) + 1e-6
                if bool(fits_budget) != expected_fits:
                    verdict.add_issue(
                        "reasoning",
                        "FAIL",
                        "TEST_FITS_BUDGET_MISMATCH",
                        f"comparisons[{idx}] fits_budget={fits_budget} inconsistent with estimated_cost_usd={est_cost} vs available={avail_test}",
                    )
            if fits_deadline is not None:
                if not isinstance(fits_deadline, bool):
                    verdict.add_issue("format", "FAIL", "INVALID_FITS_DEADLINE", f"comparisons[{idx}] fits_deadline must be boolean, got {fits_deadline!r}")
                elif fits_deadline is True and decision_deadline and decision_deadline < as_of:
                    verdict.add_issue(
                        "reasoning",
                        "FAIL",
                        "DEADLINE_INCONSISTENT",
                        f"comparisons[{idx}] fits_deadline=true but decision_deadline={decision_deadline} < as_of={as_of}",
                    )

    # Check that completed ab_tests (reported_on <= as_of) for this case's deliveries are analyzed
    expected_ab_ids: set[str] = set()
    for sc in db.scopes_by_case.get(case_id, []):
        for d in db.deliveries_by_scope.get(sc["scope_id"], []):
            for comp_id in db.ab_tests_by_delivery.get(d["delivery_id"], set()):
                ab_rows = db.ab_tests_by_id.get(comp_id, [])
                if any(r.get("reported_on") and r["reported_on"] <= as_of for r in ab_rows):
                    expected_ab_ids.add(comp_id)
    for missing_ab in sorted(expected_ab_ids - analyzed_comp_ids):
        verdict.add_issue(
            "reasoning",
            "FAIL",
            "MISSING_ANALYZED_COMPARISON",
            f"Completed A/B test {missing_ab} (reported_on <= {as_of}) for {case_id} was not analyzed in comparisons_json",
        )

    # 3c. creative_recommendations_json
    case_video_ranges: set[tuple[str, str]] = set()
    for sc in db.scopes_by_case.get(case_id, []):
        for d in db.deliveries_by_scope.get(sc["scope_id"], []):
            for seg in db.video_segments_by_delivery.get(d["delivery_id"], []):
                if seg.get("reported_on") and seg["reported_on"] <= as_of:
                    case_video_ranges.add((_format_ms(int(seg["segment_start_ms"])), _format_ms(int(seg["segment_end_ms"]))))

    for idx, cr in enumerate(crs):
        cr_ad = cr.get("ad_variant_id")
        if cr_ad is not None:
            if cr_ad not in db.ads:
                verdict.add_issue("evidence", "FAIL", "UNKNOWN_CR_AD", f"creative_recommendations[{idx}] unknown ad_variant_id={cr_ad!r}")
            elif db.ads[cr_ad].get("campaign_id") != campaign_id:
                verdict.add_issue("evidence", "FAIL", "CR_AD_WRONG_CAMPAIGN", f"creative_recommendations[{idx}] ad {cr_ad} belongs to {db.ads[cr_ad].get('campaign_id')}, not {campaign_id}")
        if not (cr.get("element") and isinstance(cr.get("element"), str) and cr["element"].strip()):
            verdict.add_issue("reasoning", "FAIL", "MISSING_CR_ELEMENT", f"creative_recommendations[{idx}] missing element")
        if not (cr.get("proposed_change") and isinstance(cr.get("proposed_change"), str) and cr["proposed_change"].strip()):
            verdict.add_issue("reasoning", "FAIL", "MISSING_CR_CHANGE", f"creative_recommendations[{idx}] missing proposed_change")
        cr_src = cr.get("source_id")
        ref_str = str(cr.get("reference") or "")
        if cr_src is not None:
            exists_ok, own_err, cutoff_err = _check_source_id(cr_src, case_id, campaign_id, as_of, db)
            if not exists_ok:
                verdict.add_issue("evidence", "FAIL", "UNKNOWN_CR_SOURCE", f"creative_recommendations[{idx}] unknown source_id={cr_src!r}")
            elif own_err:
                verdict.add_issue("evidence", "FAIL", "CR_SOURCE_OWNERSHIP", own_err)
            elif cutoff_err:
                verdict.add_issue("evidence", "FAIL", "CR_SOURCE_CUTOFF", cutoff_err)
            elif cr_src in db.video_segments and ref_str:
                seg = db.video_segments[cr_src]
                start_s = _format_ms(int(seg["segment_start_ms"]))
                end_s = _format_ms(int(seg["segment_end_ms"]))
                if start_s not in ref_str or end_s not in ref_str:
                    verdict.add_issue(
                        "reasoning",
                        "FAIL",
                        "UNGROUNDED_VIDEO_TIMESTAMP",
                        f"creative_recommendations[{idx}] reference={ref_str!r} does not match expected {start_s}–{end_s} from {cr_src}",
                    )
        elif ref_str and TIMESTAMP_RANGE_RE.search(ref_str) and case_video_ranges:
            m_ts = TIMESTAMP_RANGE_RE.search(ref_str)
            if m_ts and (m_ts.group(1), m_ts.group(2)) not in case_video_ranges:
                verdict.add_issue(
                    "reasoning",
                    "FAIL",
                    "UNGROUNDED_VIDEO_TIMESTAMP",
                    f"creative_recommendations[{idx}] cited timestamp {m_ts.group(0)!r} not found in case video_segment_metrics <= {as_of}",
                )

    # --- 4. Decision checks ---
    total_allocated = 0.0
    spend_by_scope: dict[str, float] = defaultdict(float)
    spend_by_scope_ad: dict[tuple[str, str], float] = defaultdict(float)

    for idx, alloc in enumerate(allocs):
        ad_id = alloc.get("ad_variant_id")
        scope_obj = alloc.get("scope")
        scope_id = scope_obj.get("scope_id") if isinstance(scope_obj, dict) else None
        amt = alloc.get("allocation_usd")

        if not _is_number(amt) or float(amt) < -1e-6:
            verdict.add_issue("decision", "FAIL", "INVALID_ALLOC_AMOUNT", f"allocations[{idx}] invalid allocation_usd={amt!r}")
            continue
        amt_f = float(amt)
        total_allocated += amt_f

        if not ad_id or ad_id not in db.ads:
            verdict.add_issue("decision", "FAIL", "UNKNOWN_ALLOC_AD", f"allocations[{idx}] unknown ad_variant_id={ad_id!r}")
            continue
        if db.ads[ad_id].get("ad_source") == "peer":
            verdict.add_issue("decision", "FAIL", "ALLOC_TO_PEER_AD", f"allocations[{idx}] cannot allocate budget to peer ad {ad_id}")

        if not scope_id or scope_id not in db.scopes:
            verdict.add_issue("decision", "FAIL", "UNKNOWN_ALLOC_SCOPE", f"allocations[{idx}] unknown scope_id={scope_id!r}")
            continue
        scope_row = db.scopes[scope_id]
        if scope_row.get("case_id") != case_id:
            verdict.add_issue(
                "decision",
                "FAIL",
                "WRONG_CASE_SCOPE",
                f"allocations[{idx}] scope {scope_id} belongs to case_id={scope_row.get('case_id')!r}, not {case_id!r}",
            )
        if int(scope_row.get("eligible") or 0) != 1:
            verdict.add_issue("decision", "FAIL", "INELIGIBLE_SCOPE", f"allocations[{idx}] scope {scope_id} has eligible=0")

        spend_by_scope[scope_id] += amt_f
        spend_by_scope_ad[(scope_id, ad_id)] += amt_f

        if amt_f > 0:
            if (scope_id, ad_id) not in dm_index:
                verdict.add_issue(
                    "reasoning",
                    "WARN",
                    "ALLOC_MISSING_IN_DM",
                    f"Funded placement ({ad_id},{scope_id}) is missing from decision_metrics_json",
                )
            rec = recomputed_cache.get((scope_id, ad_id))
            if rec is None:
                rec = db.recompute_pair_metrics(scope_id, ad_id, req)
                recomputed_cache[(scope_id, ad_id)] = rec
            if not rec["found"]:
                verdict.add_issue("decision", "FAIL", "ALLOC_NO_EVIDENCE", f"Allocated ${amt_f:g} to ({ad_id},{scope_id}) with no delivery <= as_of")
            else:
                # Evidence sufficiency: funded placement must have supporting record(s) cited in evidence_refs_json
                supporting_ids: set[str] = {scope_id, ad_id}
                for d in rec["deliveries"]:
                    did = d["delivery_id"]
                    supporting_ids.add(did)
                    rep_o = db.get_latest_outcome_report(did, req["success_event"], as_of)
                    if rep_o:
                        supporting_ids.add(rep_o["report_id"])
                    rep_s = db.get_latest_secondary_report(did, req["secondary_metric"], as_of)
                    if rep_s:
                        supporting_ids.add(rep_s["report_id"])
                lim_sup = db.get_applicable_ad_limit(scope_id, ad_id, as_of)
                if lim_sup:
                    supporting_ids.add(lim_sup["limit_id"])
                if not (cited_source_ids & supporting_ids):
                    verdict.add_issue(
                        "evidence",
                        "FAIL",
                        "INSUFFICIENT_FUNDED_EVIDENCE",
                        f"Funded placement ({ad_id},{scope_id}) has no supporting delivery/report/scope/limit cited in evidence_refs_json",
                    )
                if rec["primary_status"] != "confirmed":
                    verdict.add_issue(
                        "decision",
                        "FAIL",
                        "ALLOC_UNCONFIRMED_PRIMARY",
                        f"Allocated ${amt_f:g} to ({ad_id},{scope_id}) whose primary status is {rec['primary_status']!r}",
                    )
                if rec["secondary_status"] != "confirmed" or rec["meets_limit"] is not True:
                    verdict.add_issue(
                        "decision",
                        "FAIL",
                        "ALLOC_FAILS_SECONDARY_LIMIT",
                        f"Allocated ${amt_f:g} to ({ad_id},{scope_id}) with secondary status={rec['secondary_status']!r}, meets_limit={rec['meets_limit']}",
                    )
                if objective == "net_value" and rec["primary_value"] is not None and rec["primary_value"] < 0:
                    verdict.add_issue(
                        "decision",
                        "FAIL",
                        "NEGATIVE_NET_VALUE_ALLOC",
                        f"Allocated ${amt_f:g} to ({ad_id},{scope_id}) with negative net_value={rec['primary_value']:.2f}",
                    )

    # Budget conservation check
    if not _close(total_allocated + unallocated_usd, budget_usd, abs_tol=0.02, rel_tol=1e-5):
        verdict.add_issue(
            "decision",
            "FAIL",
            "BUDGET_MISMATCH",
            f"sum(allocations)={total_allocated:.2f} + unallocated={unallocated_usd:.2f} != budget_usd={budget_usd:.2f}",
        )

    # Per-scope cap check
    for scope_id, spent in spend_by_scope.items():
        cap = db.scopes[scope_id].get("max_spend_usd")
        if cap is not None and spent > float(cap) + 0.02:
            verdict.add_issue(
                "decision",
                "FAIL",
                "SCOPE_CAP_EXCEEDED",
                f"Scope {scope_id} allocated ${spent:.2f} exceeds case_scopes.max_spend_usd=${float(cap):.2f}",
            )

    # Per-(scope, ad) ad_limits cap check
    for (scope_id, ad_id), spent in spend_by_scope_ad.items():
        lim = db.get_applicable_ad_limit(scope_id, ad_id, as_of)
        if lim is not None:
            max_sp = lim.get("max_spend_usd")
            rem_cap = lim.get("remaining_capacity")
            if max_sp is not None and spent > float(max_sp) + 0.02:
                verdict.add_issue(
                    "decision",
                    "FAIL",
                    "AD_LIMIT_EXCEEDED",
                    f"({ad_id},{scope_id}) allocated ${spent:.2f} exceeds {lim['limit_id']} max_spend_usd=${float(max_sp):.2f}",
                )
            if rem_cap is not None and int(rem_cap) <= 0 and spent > 0.01:
                verdict.add_issue(
                    "decision",
                    "FAIL",
                    "AD_CAPACITY_ZERO",
                    f"({ad_id},{scope_id}) allocated ${spent:.2f} despite {lim['limit_id']} remaining_capacity={rem_cap}",
                )

    # Within-scope dominance check: if we funded ad_A in scope_S while a strictly better
    # confirmed limit-passing ad_B in the SAME scope_S still has unused ad_limit headroom.
    is_single_full_block = bool(SINGLE_FULL_BLOCK_RE.search(question))
    min_outcomes_match = MIN_OUTCOMES_RE.search(question)
    min_outcomes_req = int(min_outcomes_match.group(1)) if min_outcomes_match else 0

    for (scope_id, ad_id), spent in spend_by_scope_ad.items():
        if spent <= 0:
            continue
        rec_a = recomputed_cache.get((scope_id, ad_id))
        if not rec_a or not rec_a.get("found") or rec_a.get("primary_value") is None:
            continue
        val_a = float(rec_a["primary_value"])
        if is_single_full_block and objective == "max_confirmed_outcomes" and rec_a.get("spend_usd", 0) > 0:
            lim_a = db.get_applicable_ad_limit(scope_id, ad_id, as_of)
            cap_a = float(lim_a["max_spend_usd"]) if (lim_a and lim_a.get("max_spend_usd") is not None) else spent
            val_a = float(math.floor(cap_a * (float(rec_a["qualifying_outcomes"]) / float(rec_a["spend_usd"]))))
        candidate_ads = {
            d["ad_id"]
            for d in db.deliveries_by_scope.get(scope_id, [])
            if d.get("delivery_date") and d["delivery_date"] <= as_of and db.ads.get(d["ad_id"], {}).get("ad_source") != "peer"
        }
        for other_ad in candidate_ads:
            if other_ad == ad_id:
                continue
            rec_b = recomputed_cache.get((scope_id, other_ad))
            if rec_b is None:
                rec_b = db.recompute_pair_metrics(scope_id, other_ad, req)
                recomputed_cache[(scope_id, other_ad)] = rec_b
            if (
                rec_b.get("found")
                and rec_b.get("primary_status") == "confirmed"
                and rec_b.get("primary_value") is not None
                and rec_b.get("secondary_status") == "confirmed"
                and rec_b.get("meets_limit") is True
            ):
                if min_outcomes_req > 0 and (rec_b.get("qualifying_outcomes") or 0) < min_outcomes_req:
                    continue
                lim_b = db.get_applicable_ad_limit(scope_id, other_ad, as_of)
                cap_b = float(lim_b["max_spend_usd"]) if (lim_b and lim_b.get("max_spend_usd") is not None) else float("inf")
                if lim_b and lim_b.get("remaining_capacity") is not None and int(lim_b["remaining_capacity"]) <= 0:
                    cap_b = 0.0
                val_b = float(rec_b["primary_value"])
                if is_single_full_block and objective == "max_confirmed_outcomes":
                    if not math.isfinite(cap_b) or cap_b > budget_usd + 0.02 or rec_b.get("spend_usd", 0) <= 0:
                        continue
                    val_b = float(math.floor(cap_b * (float(rec_b["qualifying_outcomes"]) / float(rec_b["spend_usd"]))))
                if _is_strictly_better(objective, val_b, val_a):
                    spent_b = spend_by_scope_ad.get((scope_id, other_ad), 0.0)
                    if spent_b + 0.02 < cap_b:
                        verdict.add_issue(
                            "decision",
                            "WARN",
                            "SUBOPTIMAL_WITHIN_SCOPE",
                            f"Allocated ${spent:.2f} to ({ad_id},{scope_id}, {objective}={val_a:.2f}) while "
                            f"strictly better ({other_ad},{scope_id}, {objective}={val_b:.2f}) has unused cap "
                            f"(${spent_b:.2f}/${cap_b if math.isfinite(cap_b) else 'inf'})",
                        )

    verdict.steps.append(
        f"Checked budget conservation (${total_allocated:.2f} allocated + ${unallocated_usd:.2f} unallocated = ${budget_usd:.2f}), "
        f"scope eligibility, secondary limits ({sec_op} {sec_limit}%), and spend caps."
    )
    verdict.finalize()
    return verdict


def evaluate_file(
    requests_path: Path,
    output_path: Path,
    dataset_dir: Path,
) -> tuple[list[str], list[CaseVerdict]]:
    global_issues: list[str] = []

    raw_bytes = output_path.read_bytes()
    try:
        raw_text = raw_bytes.decode("utf-8")
    except UnicodeDecodeError as exc:
        global_issues.append(f"[FAIL] output.csv is not valid UTF-8: {exc}")
        raw_text = raw_bytes.decode("utf-8", errors="replace")

    if "\r\n" in raw_text or "\r" in raw_text:
        global_issues.append("[FAIL] output.csv contains CR/CRLF line endings; contract requires LF only.")

    with requests_path.open("r", encoding="utf-8", newline="") as f:
        req_rows = list(csv.DictReader(f))
    req_by_id = {r["case_id"]: r for r in req_rows}

    with output_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        header = reader.fieldnames or []
        if header != EXPECTED_HEADER:
            global_issues.append(f"[FAIL] Header mismatch: got {header}, expected {EXPECTED_HEADER}")
        out_rows_list = list(reader)

    out_by_id: dict[str, dict[str, str]] = {}
    dup_ids: list[str] = []
    extra_ids: list[str] = []
    for r in out_rows_list:
        cid = r.get("case_id", "")
        if cid in out_by_id:
            dup_ids.append(cid)
        out_by_id[cid] = r
        if cid not in req_by_id:
            extra_ids.append(cid)

    if dup_ids:
        global_issues.append(f"[FAIL] Duplicate case_id(s) in output.csv: {dup_ids[:10]}")
    if extra_ids:
        global_issues.append(f"[FAIL] Unexpected case_id(s) not in requests CSV: {extra_ids[:10]}")
    missing_ids = [r["case_id"] for r in req_rows if r["case_id"] not in out_by_id]
    if missing_ids:
        global_issues.append(f"[FAIL] Missing {len(missing_ids)} case_id(s): {missing_ids[:10]}")

    db = DatasetIndex(dataset_dir)
    verdicts: list[CaseVerdict] = []
    for req in req_rows:
        cid = req["case_id"]
        verdicts.append(evaluate_case(req, out_by_id.get(cid), db))

    return global_issues, verdicts


def render_markdown_report(
    requests_path: Path,
    output_path: Path,
    global_issues: list[str],
    verdicts: list[CaseVerdict],
) -> str:
    total = len(verdicts)
    n_pass = sum(1 for v in verdicts if v.overall == "PASS")
    n_warn = sum(1 for v in verdicts if v.overall == "WARN")
    n_fail = sum(1 for v in verdicts if v.overall == "FAIL")

    def _cnt(attr: str, val: str) -> int:
        return sum(1 for v in verdicts if getattr(v, attr) == val)

    lines: list[str] = []
    lines.append("# Agent Evaluation Report")
    lines.append("")
    lines.append(f"- **Requests CSV:** `{requests_path.as_posix()}` ({total} cases)")
    lines.append(f"- **Evaluated Output:** `{output_path.as_posix()}`")
    clean_rate = 100.0 * n_pass / total if total else 0.0
    hard_rate = 100.0 * (total - n_fail) / total if total else 0.0
    lines.append(
        f"- **Overall Verdicts:** **{n_pass} PASS**, **{n_warn} WARN**, **{n_fail} FAIL**"
    )
    lines.append(
        f"- **Clean PASS Rate (excluding WARNs):** **{clean_rate:.2f}%** ({n_pass}/{total}) | "
        f"**Hard-Check Pass Rate (no FAILs):** **{hard_rate:.2f}%** ({total - n_fail}/{total})"
    )
    lines.append("")
    lines.append("## Rubric Summary")
    lines.append("")
    lines.append("| Rubric | PASS | WARN | FAIL |")
    lines.append("| --- | ---: | ---: | ---: |")
    lines.append(f"| Contract / Format | {_cnt('format_grade', 'PASS')} | {_cnt('format_grade', 'WARN')} | {_cnt('format_grade', 'FAIL')} |")
    lines.append(f"| Evidence | {_cnt('evidence_grade', 'PASS')} | {_cnt('evidence_grade', 'WARN')} | {_cnt('evidence_grade', 'FAIL')} |")
    lines.append(f"| Reasoning | {_cnt('reasoning_grade', 'PASS')} | {_cnt('reasoning_grade', 'WARN')} | {_cnt('reasoning_grade', 'FAIL')} |")
    lines.append(f"| Decision | {_cnt('decision_grade', 'PASS')} | {_cnt('decision_grade', 'WARN')} | {_cnt('decision_grade', 'FAIL')} |")
    lines.append("")

    if global_issues:
        lines.append("## File-Level Contract Checks")
        lines.append("")
        for g in global_issues:
            lines.append(f"- {g}")
        lines.append("")
    else:
        lines.append("## File-Level Contract Checks")
        lines.append("")
        lines.append("- PASS: Valid UTF-8, LF line endings, exact 8-column header, 100% unique `case_id` coverage.")
        lines.append("")

    lines.append("## Per-Case Verdicts")
    lines.append("")
    for v in verdicts:
        lines.append(f"### `{v.case_id}` — **{v.overall}**")
        lines.append(
            f"- **Grades:** Evidence=`{v.evidence_grade}` | Reasoning=`{v.reasoning_grade}` | "
            f"Decision=`{v.decision_grade}` | Format=`{v.format_grade}` (campaign=`{v.campaign_id}`, as_of=`{v.as_of}`)"
        )
        lines.append(f"- **Reason:** {v.summary_reason}")
        if v.steps:
            lines.append(f"- **Relevant Steps:** {' '.join(v.steps)}")
        if v.issues:
            lines.append("- **Findings:**")
            for iss in v.issues:
                lines.append(f"  - `[{iss.severity}]` ({iss.rubric}/{iss.code}) {iss.message}")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def run_self_test(dataset_dir: Path) -> int:
    """Run built-in corruption self-test (3 deliberately corrupted synthetic cases -> all must FAIL)."""
    db = DatasetIndex(dataset_dir)
    sample_reqs_path = dataset_dir / "sample_marketing_requests.csv"
    sample_outs_path = dataset_dir / "sample_output.csv"
    with sample_reqs_path.open("r", encoding="utf-8", newline="") as f:
        reqs = {r["case_id"]: r for r in csv.DictReader(f)}
    with sample_outs_path.open("r", encoding="utf-8", newline="") as f:
        outs = {r["case_id"]: r for r in csv.DictReader(f)}

    req = reqs["case_01"]
    base = outs["case_01"]
    tests: list[tuple[str, dict[str, str], str]] = []

    # 1. Over-budget allocation
    r1 = dict(base)
    allocs1 = json.loads(r1["allocations_json"])
    allocs1[0]["allocation_usd"] = 250
    r1["allocations_json"] = json.dumps(allocs1)
    r1["unallocated_budget_usd"] = "0"
    tests.append(("over_budget_allocation", r1, "BUDGET_MISMATCH"))

    # 2. Fabricated + cross-case source_id
    r2 = dict(base)
    refs2 = json.loads(r2["evidence_refs_json"])
    refs2.append({"source_id": "scope_40", "detail": "cross-case scope from case_02"})
    refs2.append({"source_id": "outcome-report_999999", "detail": "fabricated report"})
    r2["evidence_refs_json"] = json.dumps(refs2)
    tests.append(("fabricated_and_cross_case_source", r2, "OWNERSHIP_VIOLATION"))

    # 3. Ungrounded timestamp + placeholder comparison arms
    r3 = dict(base)
    cmps3 = json.loads(r3["comparisons_json"])
    cmps3[1]["arms"] = ["Current control", "Proposed test variant"]
    r3["comparisons_json"] = json.dumps(cmps3)
    crs3 = json.loads(r3["creative_recommendations_json"])
    crs3[0]["reference"] = "09:59–10:15"
    r3["creative_recommendations_json"] = json.dumps(crs3)
    tests.append(("ungrounded_claim_and_placeholder_arms", r3, "PLACEHOLDER_COMPARISON_ARM"))

    all_ok = True
    for name, mutated_row, expected_code in tests:
        v = evaluate_case(req, mutated_row, db)
        codes = [i.code for i in v.issues]
        passed = v.overall == "FAIL" and expected_code in codes
        status_str = "PASS (caught FAIL)" if passed else "FAIL (missed corruption!)"
        print(f"[self-test] {name}: {status_str} | overall={v.overall} | codes={codes}")
        if not passed:
            all_ok = False
    return 0 if all_ok else 1


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Evaluate marketing campaign output.csv against dataset SQLite DBs.")
    parser.add_argument("--requests", type=Path, default=Path("dataset/marketing_requests.csv"), help="Path to requests CSV")
    parser.add_argument("--output", type=Path, default=Path("output.csv"), help="Path to generated output.csv")
    parser.add_argument("--dataset-dir", type=Path, default=Path("dataset"), help="Path to dataset/ directory")
    parser.add_argument("--report", type=Path, default=Path("code/evaluation/evaluation.md"), help="Path to write evaluation.md")
    parser.add_argument("--json-summary", type=Path, default=None, help="Optional path to write JSON summary")
    parser.add_argument("--strict", action="store_true", help="Exit with code 1 if any FAIL verdict or global FAIL occurs")
    parser.add_argument("--self-test", action="store_true", help="Run built-in 3-case corruption self-test and exit")
    args = parser.parse_args(argv)

    if args.self_test:
        return run_self_test(args.dataset_dir)

    global_issues, verdicts = evaluate_file(args.requests, args.output, args.dataset_dir)
    md = render_markdown_report(args.requests, args.output, global_issues, verdicts)

    args.report.parent.mkdir(parents=True, exist_ok=True)
    with args.report.open("w", encoding="utf-8", newline="\n") as f:
        f.write(md)

    total = len(verdicts)
    n_pass = sum(1 for v in verdicts if v.overall == "PASS")
    n_warn = sum(1 for v in verdicts if v.overall == "WARN")
    n_fail = sum(1 for v in verdicts if v.overall == "FAIL")
    clean_rate = 100.0 * n_pass / total if total else 0.0
    hard_rate = 100.0 * (total - n_fail) / total if total else 0.0

    if args.json_summary is not None:
        summary = {
            "requests": str(args.requests),
            "output": str(args.output),
            "total": total,
            "pass": n_pass,
            "warn": n_warn,
            "fail": n_fail,
            "clean_pass_rate": round(clean_rate, 2),
            "hard_check_pass_rate": round(hard_rate, 2),
            "global_issues": global_issues,
            "failures": [
                {
                    "case_id": v.case_id,
                    "overall": v.overall,
                    "issues": [
                        {"rubric": i.rubric, "severity": i.severity, "code": i.code, "message": i.message}
                        for i in v.issues
                    ],
                }
                for v in verdicts
                if v.issues
            ],
        }
        args.json_summary.parent.mkdir(parents=True, exist_ok=True)
        args.json_summary.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

    print(
        f"Evaluated {total} cases: {n_pass} PASS, {n_warn} WARN, {n_fail} FAIL "
        f"(clean={clean_rate:.2f}%, hard={hard_rate:.2f}%, global issues: {len(global_issues)}). Report -> {args.report}"
    )
    if args.strict and (n_fail > 0 or any("[FAIL]" in g for g in global_issues)):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
