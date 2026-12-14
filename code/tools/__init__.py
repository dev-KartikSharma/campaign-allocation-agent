"""Deterministic data access, evidence retrieval, and metric/budget tools."""

from .db import DatasetStore, load_requests, parse_media_paths
from .evidence import (
    format_ms_timestamp,
    format_segment_range,
    retrieve_case_evidence,
)
from .metrics import (
    build_decision_metrics,
    compute_primary_metric,
    compute_secondary_metric,
    evaluate_secondary_limit,
    solve_budget_allocation,
)

__all__ = [
    "DatasetStore",
    "load_requests",
    "parse_media_paths",
    "format_ms_timestamp",
    "format_segment_range",
    "retrieve_case_evidence",
    "compute_primary_metric",
    "compute_secondary_metric",
    "evaluate_secondary_limit",
    "build_decision_metrics",
    "solve_budget_allocation",
]
