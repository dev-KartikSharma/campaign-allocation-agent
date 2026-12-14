"""Read-only SQLite accessors for all 8 dataset DBs and campaign brief loader."""

from __future__ import annotations

import csv
import re
import sqlite3
from pathlib import Path
from typing import Any

DB_NAMES = (
    "ads",
    "case_scopes",
    "delivery_report",
    "outcome_reports",
    "secondary_reports",
    "ad_limits",
    "ab_tests",
    "video_segment_metrics",
)

_CAMPAIGN_ID_RE = re.compile(r"\*\*Campaign ID\*\*\s*`([^`]+)`")


def parse_media_paths(media_path: str | None) -> list[str]:
    """Split a potentially newline-separated media_path string into clean paths."""
    if not media_path:
        return []
    return [line.strip() for line in media_path.splitlines() if line.strip()]


def _parse_optional_float(value: str | None) -> float | None:
    if value is None:
        return None
    text = value.strip()
    if text == "":
        return None
    return float(text)


def load_requests(csv_path: str | Path) -> list[dict[str, Any]]:
    """Load marketing_requests.csv or sample_marketing_requests.csv with typed numerics."""
    path = Path(csv_path)
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8", newline="") as f:
        for raw in csv.DictReader(f):
            row: dict[str, Any] = dict(raw)
            row["budget_usd"] = _parse_optional_float(raw.get("budget_usd"))
            row["outcome_value_usd"] = _parse_optional_float(raw.get("outcome_value_usd"))
            row["incentive_cost_usd"] = _parse_optional_float(raw.get("incentive_cost_usd"))
            row["secondary_limit_pct"] = _parse_optional_float(raw.get("secondary_limit_pct"))
            rows.append(row)
    return rows


class DatasetStore:
    """Read-only accessor for the 8 SQLite databases and campaign briefs."""

    def __init__(self, dataset_dir: str | Path = "dataset") -> None:
        self.dataset_dir = Path(dataset_dir).resolve()
        self._conns: dict[str, sqlite3.Connection] = {}
        self._briefs_by_campaign_id: dict[str, dict[str, Any]] | None = None

    def __enter__(self) -> "DatasetStore":
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        self.close()

    def close(self) -> None:
        for conn in self._conns.values():
            conn.close()
        self._conns.clear()

    def _conn(self, db_name: str) -> sqlite3.Connection:
        if db_name not in DB_NAMES:
            raise ValueError(f"Unknown database: {db_name}")
        if db_name not in self._conns:
            db_path = self.dataset_dir / f"{db_name}.sqlite"
            if not db_path.exists():
                raise FileNotFoundError(f"SQLite database not found: {db_path}")
            uri = f"{db_path.as_uri()}?mode=ro"
            conn = sqlite3.connect(uri, uri=True, check_same_thread=False)
            conn.row_factory = sqlite3.Row
            self._conns[db_name] = conn
        return self._conns[db_name]

    def query(
        self, db_name: str, sql: str, params: tuple[Any, ...] | list[Any] = ()
    ) -> list[dict[str, Any]]:
        cur = self._conn(db_name).execute(sql, params)
        return [dict(row) for row in cur.fetchall()]

    # ---- Campaign briefs ----

    def _load_briefs(self) -> dict[str, dict[str, Any]]:
        if self._briefs_by_campaign_id is not None:
            return self._briefs_by_campaign_id
        briefs_dir = self.dataset_dir / "campaign_briefs"
        mapping: dict[str, dict[str, Any]] = {}
        if briefs_dir.is_dir():
            for md_path in sorted(briefs_dir.glob("*.md")):
                text = md_path.read_text(encoding="utf-8")
                m = _CAMPAIGN_ID_RE.search(text)
                if not m:
                    continue
                campaign_id = m.group(1).strip()
                first_line = text.splitlines()[0].lstrip("#").strip() if text else ""
                mapping[campaign_id] = {
                    "campaign_id": campaign_id,
                    "filename": md_path.name,
                    "path": str(md_path),
                    "title": first_line,
                    "content": text,
                }
        self._briefs_by_campaign_id = mapping
        return mapping

    def get_campaign_brief(self, campaign_id: str) -> dict[str, Any] | None:
        return self._load_briefs().get(campaign_id)

    def list_campaign_briefs(self) -> dict[str, dict[str, Any]]:
        return dict(self._load_briefs())

    # ---- ads.sqlite ----

    def get_ads_for_campaign(
        self, campaign_id: str, ad_source: str | None = None
    ) -> list[dict[str, Any]]:
        if ad_source is not None:
            rows = self.query(
                "ads",
                "SELECT * FROM ads WHERE campaign_id = ? AND ad_source = ? ORDER BY ad_id",
                (campaign_id, ad_source),
            )
        else:
            rows = self.query(
                "ads",
                "SELECT * FROM ads WHERE campaign_id = ? ORDER BY ad_id",
                (campaign_id,),
            )
        for row in rows:
            row["media_paths"] = parse_media_paths(row.get("media_path"))
        return rows

    def get_ads_by_ids(self, ad_ids: list[str]) -> dict[str, dict[str, Any]]:
        if not ad_ids:
            return {}
        placeholders = ",".join("?" for _ in ad_ids)
        rows = self.query(
            "ads",
            f"SELECT * FROM ads WHERE ad_id IN ({placeholders}) ORDER BY ad_id",
            list(ad_ids),
        )
        result: dict[str, dict[str, Any]] = {}
        for row in rows:
            row["media_paths"] = parse_media_paths(row.get("media_path"))
            result[row["ad_id"]] = row
        return result

    # ---- case_scopes.sqlite ----

    def get_case_scopes(self, case_id: str) -> list[dict[str, Any]]:
        return self.query(
            "case_scopes",
            "SELECT * FROM case_scopes WHERE case_id = ? ORDER BY scope_id",
            (case_id,),
        )

    def get_scopes_by_ids(self, scope_ids: list[str]) -> dict[str, dict[str, Any]]:
        if not scope_ids:
            return {}
        placeholders = ",".join("?" for _ in scope_ids)
        rows = self.query(
            "case_scopes",
            f"SELECT * FROM case_scopes WHERE scope_id IN ({placeholders}) ORDER BY scope_id",
            list(scope_ids),
        )
        return {row["scope_id"]: row for row in rows}

    def get_peer_scopes(self) -> list[dict[str, Any]]:
        return self.query(
            "case_scopes",
            "SELECT * FROM case_scopes WHERE case_id IS NULL ORDER BY scope_id",
        )

    # ---- delivery_report.sqlite ----

    def get_deliveries_for_scopes(self, scope_ids: list[str]) -> list[dict[str, Any]]:
        if not scope_ids:
            return []
        placeholders = ",".join("?" for _ in scope_ids)
        return self.query(
            "delivery_report",
            f"SELECT * FROM delivery_report WHERE scope_id IN ({placeholders}) ORDER BY delivery_id",
            list(scope_ids),
        )

    def get_deliveries_for_ads(self, ad_ids: list[str]) -> list[dict[str, Any]]:
        if not ad_ids:
            return []
        placeholders = ",".join("?" for _ in ad_ids)
        return self.query(
            "delivery_report",
            f"SELECT * FROM delivery_report WHERE ad_id IN ({placeholders}) ORDER BY delivery_id",
            list(ad_ids),
        )

    def get_deliveries_by_ids(self, delivery_ids: list[str]) -> dict[str, dict[str, Any]]:
        if not delivery_ids:
            return {}
        placeholders = ",".join("?" for _ in delivery_ids)
        rows = self.query(
            "delivery_report",
            f"SELECT * FROM delivery_report WHERE delivery_id IN ({placeholders}) ORDER BY delivery_id",
            list(delivery_ids),
        )
        return {row["delivery_id"]: row for row in rows}

    # ---- outcome_reports.sqlite ----

    def get_outcome_reports_for_deliveries(
        self, delivery_ids: list[str], as_of: str | None = None
    ) -> list[dict[str, Any]]:
        if not delivery_ids:
            return []
        placeholders = ",".join("?" for _ in delivery_ids)
        params: list[Any] = list(delivery_ids)
        sql = f"SELECT * FROM outcome_reports WHERE delivery_id IN ({placeholders})"
        if as_of is not None:
            sql += " AND reported_on <= ?"
            params.append(as_of)
        sql += " ORDER BY delivery_id, event, reported_on, report_id"
        return self.query("outcome_reports", sql, params)

    # ---- secondary_reports.sqlite ----

    def get_secondary_reports_for_deliveries(
        self, delivery_ids: list[str], as_of: str | None = None
    ) -> list[dict[str, Any]]:
        if not delivery_ids:
            return []
        placeholders = ",".join("?" for _ in delivery_ids)
        params: list[Any] = list(delivery_ids)
        sql = f"SELECT * FROM secondary_reports WHERE delivery_id IN ({placeholders})"
        if as_of is not None:
            sql += " AND reported_on <= ?"
            params.append(as_of)
        sql += " ORDER BY delivery_id, metric, reported_on, report_id"
        return self.query("secondary_reports", sql, params)

    # ---- ad_limits.sqlite ----

    def get_ad_limits_for_scopes(
        self,
        scope_ids: list[str],
        as_of: str | None = None,
        effective_only: bool = False,
    ) -> list[dict[str, Any]]:
        if not scope_ids:
            return []
        placeholders = ",".join("?" for _ in scope_ids)
        params: list[Any] = list(scope_ids)
        sql = f"SELECT * FROM ad_limits WHERE scope_id IN ({placeholders})"
        if as_of is not None:
            sql += " AND reported_on <= ?"
            params.append(as_of)
            if effective_only:
                sql += " AND effective_on <= ?"
                params.append(as_of)
        sql += " ORDER BY scope_id, ad_id, effective_on, reported_on, limit_id"
        return self.query("ad_limits", sql, params)

    # ---- ab_tests.sqlite ----

    def get_ab_tests_for_deliveries(
        self, delivery_ids: list[str], as_of: str | None = None
    ) -> list[dict[str, Any]]:
        if not delivery_ids:
            return []
        placeholders = ",".join("?" for _ in delivery_ids)
        params: list[Any] = list(delivery_ids)
        sql = f"SELECT DISTINCT comparison_id FROM ab_tests WHERE delivery_id IN ({placeholders})"
        if as_of is not None:
            sql += " AND reported_on <= ?"
            params.append(as_of)
        comp_rows = self.query("ab_tests", sql, params)
        comp_ids = [r["comparison_id"] for r in comp_rows]
        if not comp_ids:
            return []
        c_placeholders = ",".join("?" for _ in comp_ids)
        c_params: list[Any] = list(comp_ids)
        c_sql = f"SELECT * FROM ab_tests WHERE comparison_id IN ({c_placeholders})"
        if as_of is not None:
            c_sql += " AND reported_on <= ?"
            c_params.append(as_of)
        c_sql += " ORDER BY comparison_id, arm_id, delivery_id"
        return self.query("ab_tests", c_sql, c_params)

    # ---- video_segment_metrics.sqlite ----

    def get_video_segments_for_deliveries(
        self, delivery_ids: list[str], as_of: str | None = None
    ) -> list[dict[str, Any]]:
        if not delivery_ids:
            return []
        placeholders = ",".join("?" for _ in delivery_ids)
        params: list[Any] = list(delivery_ids)
        sql = f"SELECT * FROM video_segment_metrics WHERE delivery_id IN ({placeholders})"
        if as_of is not None:
            sql += " AND reported_on <= ?"
            params.append(as_of)
        sql += " ORDER BY delivery_id, segment_start_ms, segment_end_ms, segment_report_id"
        return self.query("video_segment_metrics", sql, params)
