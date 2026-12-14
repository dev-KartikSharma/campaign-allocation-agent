#!/usr/bin/env python3
"""Campaign Budget Review Agent CLI for HackerRank Orchestrate · December 2026."""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import sys
import time
from pathlib import Path

# Ensure `code/` is on sys.path so `tools.*` and `agent.*` resolve cleanly without colliding with stdlib `code`.
CODE_DIR = Path(__file__).resolve().parent
if str(CODE_DIR) not in sys.path:
    sys.path.insert(0, str(CODE_DIR))

from agent.llm import LLMClient, UsageTracker, auto_detect_provider  # noqa: E402
from agent.pipeline import run_batch  # noqa: E402
from tools.db import load_requests  # noqa: E402

OUTPUT_HEADER = [
    "case_id",
    "allocations_json",
    "unallocated_budget_usd",
    "decision_metrics_json",
    "creative_recommendations_json",
    "comparisons_json",
    "evidence_refs_json",
    "rationale",
]


def write_output_csv(rows: list[dict[str, str]], output_path: Path) -> None:
    """Write output.csv with strict UTF-8 encoding, LF line endings, and exact 8-column header."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=OUTPUT_HEADER,
            lineterminator="\n",
            extrasaction="ignore",
        )
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run the Campaign Budget Review Agent on marketing_requests.csv."
    )
    parser.add_argument(
        "--requests",
        type=Path,
        default=Path("dataset/marketing_requests.csv"),
        help="Path to input marketing requests CSV.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("output.csv"),
        help="Path to write generated output.csv.",
    )
    parser.add_argument(
        "--dataset-dir",
        type=Path,
        default=Path("dataset"),
        help="Path to dataset/ directory containing SQLite DBs, briefs, and media.",
    )
    parser.add_argument(
        "--mode",
        choices=("auto", "llm", "deterministic"),
        default="auto",
        help="Execution mode: 'llm' (API required), 'deterministic' (offline), or 'auto' (llm if API key present, else deterministic).",
    )
    parser.add_argument(
        "--provider",
        choices=("auto", "gemini", "openai", "anthropic", "openrouter", "openai_compat"),
        default="auto",
        help="LLM provider (default: auto-detect from environment/.env).",
    )
    parser.add_argument(
        "--model",
        type=str,
        default=None,
        help="Optional model override (defaults to provider's recommended fast model).",
    )
    parser.add_argument(
        "--no-vision",
        action="store_true",
        help="Disable vision API calls for uncached creative images in llm mode.",
    )
    parser.add_argument(
        "--concurrency",
        type=int,
        default=4,
        help="Number of concurrent worker threads (default: 4).",
    )
    parser.add_argument(
        "--rpm",
        type=float,
        default=None,
        help="Optional global requests-per-minute rate limit (e.g. 13 for Gemini free tier 15 RPM).",
    )
    parser.add_argument(
        "--traces-dir",
        type=Path,
        default=Path("code/traces"),
        help="Directory to write per-case JSON agent traces.",
    )
    parser.add_argument(
        "--usage-log",
        type=Path,
        default=Path("code/evaluation/usage_log.json"),
        help="Path to write usage_log.json compatible with code/evaluation/usage_report.py.",
    )
    parser.add_argument(
        "--cache-path",
        type=Path,
        default=Path("code/cache/creative_catalog.json"),
        help="Path to persistent multimodal creative catalog cache.",
    )
    parser.add_argument(
        "--resume",
        action="store_true",
        help="Reuse valid existing per-case trace files in --traces-dir.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Optional limit on number of requests to process (for smoke tests).",
    )
    parser.add_argument(
        "--case-ids",
        type=str,
        default=None,
        help="Optional comma-separated subset of case_ids to run.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    t0 = time.perf_counter()

    requests = load_requests(args.requests)
    if args.case_ids:
        wanted = {c.strip() for c in args.case_ids.split(",") if c.strip()}
        requests = [r for r in requests if r["case_id"] in wanted]
    if args.limit is not None and args.limit > 0:
        requests = requests[: args.limit]

    run_id = dt.datetime.now(dt.timezone.utc).strftime("run-%Y%m%dT%H%M%SZ")
    tracker = UsageTracker(run_id=run_id)

    resolved_mode = args.mode
    llm_client: LLMClient | None = None

    if resolved_mode == "auto":
        try:
            auto_detect_provider(args.provider)
            resolved_mode = "llm"
        except RuntimeError:
            resolved_mode = "deterministic"
            tracker.add_note(
                "No LLM API key detected in environment/.env; ran in deterministic offline mode."
            )

    if resolved_mode == "llm":
        try:
            llm_client = LLMClient.from_env(
                provider=args.provider,
                model=args.model,
                usage_tracker=tracker,
                rpm_limit=args.rpm,
            )
            tracker.add_note(
                f"Hybrid LLM + deterministic guard run using {llm_client.provider}/{llm_client.model} "
                f"(vision={'off' if args.no_vision else 'on'})."
            )
        except RuntimeError as exc:
            print(f"[ERROR] {exc}", file=sys.stderr)
            return 2
    else:
        tracker.add_note(
            "Pure deterministic offline run (0 LLM API calls; rule-based synthesis + exact solver)."
        )

    print(
        f"Starting Campaign Budget Review Agent: mode={resolved_mode}, "
        f"requests={len(requests)}, concurrency={args.concurrency}, "
        f"provider={llm_client.provider if llm_client else 'local'}, "
        f"model={llm_client.model if llm_client else 'deterministic-local'}"
    )

    try:
        rows = run_batch(
            requests=requests,
            dataset_dir=args.dataset_dir,
            mode=resolved_mode,
            llm_client=llm_client,
            use_vision=(resolved_mode == "llm" and not args.no_vision),
            concurrency=args.concurrency,
            traces_dir=args.traces_dir,
            cache_path=args.cache_path,
            resume=args.resume,
        )
    finally:
        if llm_client is not None:
            llm_client.close()

    write_output_csv(rows, args.output)
    tracker.save(args.usage_log, num_requests=len(requests))

    elapsed = time.perf_counter() - t0
    print(
        f"Completed {len(rows)} cases in {elapsed:.2f}s -> {args.output} "
        f"(traces={args.traces_dir}, usage_log={args.usage_log})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
