#!/usr/bin/env python3
"""Token Usage and Cost Report Generator for HackerRank Orchestrate · December 2026.

Reads a JSON usage log produced by the campaign agent and writes
`code/evaluation/usage_report.md` with:
- Provider and model names used
- Number of model calls
- Input, output, and total token counts
- Average tokens per request
- Estimated total cost and estimated cost per request
- Per-model breakdowns and overall totals

Supported input JSON formats:
1. A dict with `"calls": [...]` and optional `"num_requests": int`, `"pricing_per_1m": {...}`:
   {
     "num_requests": 500,
     "run_id": "...",
     "calls": [
       {"provider": "openai", "model": "gpt-4o-mini", "input_tokens": 1200, "output_tokens": 350, "cost_usd": 0.00039}
     ]
   }
2. A dict with `"models": [...]` (pre-aggregated per-model rows):
   {
     "num_requests": 500,
     "models": [
       {"provider": "...", "model": "...", "calls": 500, "input_tokens": ..., "output_tokens": ..., "estimated_cost_usd": ...}
     ]
   }
3. A plain JSON list of call objects (`[{"provider": ..., "model": ..., "input_tokens": ..., "output_tokens": ...}, ...]`).
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any, Optional

# Default per-1M token pricing (input_usd, output_usd) used when a call omits cost_usd.
DEFAULT_PRICING_PER_1M: dict[str, tuple[float, float]] = {
    "gpt-4o": (2.50, 10.00),
    "gpt-4o-mini": (0.15, 0.60),
    "gpt-4.1": (2.00, 8.00),
    "gpt-4.1-mini": (0.40, 1.60),
    "gpt-4.1-nano": (0.10, 0.40),
    "o3-mini": (1.10, 4.40),
    "claude-3-5-sonnet": (3.00, 15.00),
    "claude-3-5-haiku": (0.80, 4.00),
    "claude-sonnet-4": (3.00, 15.00),
    "gemini-3.5-flash-lite": (0.10, 0.40),
    "gemini-3.1-flash-lite": (0.10, 0.40),
    "gemini-2.5-pro": (1.25, 10.00),
    "gemini-2.5-flash": (0.15, 0.60),
    "gemini-2.0-flash": (0.10, 0.40),
    "deterministic-local": (0.0, 0.0),
    "none": (0.0, 0.0),
}


def _lookup_rate(model: str, custom_pricing: dict[str, Any]) -> tuple[float, float]:
    if model in custom_pricing:
        entry = custom_pricing[model]
        if isinstance(entry, dict):
            return (float(entry.get("input", 0.0)), float(entry.get("output", 0.0)))
        if isinstance(entry, (list, tuple)) and len(entry) == 2:
            return (float(entry[0]), float(entry[1]))
    m_low = (model or "").lower()
    for key, rates in DEFAULT_PRICING_PER_1M.items():
        if key in m_low:
            return rates
    return (0.0, 0.0)


def aggregate_usage(
    data: Any,
    num_requests_override: Optional[int] = None,
) -> dict[str, Any]:
    """Aggregate raw usage JSON into per-model rows and overall totals."""
    custom_pricing: dict[str, Any] = {}
    num_requests = num_requests_override
    run_notes: list[str] = []

    if isinstance(data, dict):
        if num_requests is None and data.get("num_requests") is not None:
            num_requests = int(data["num_requests"])
        custom_pricing = data.get("pricing_per_1m") or {}
        if data.get("notes"):
            if isinstance(data["notes"], list):
                run_notes.extend(str(n) for n in data["notes"])
            else:
                run_notes.append(str(data["notes"]))
        raw_models = data.get("models")
        raw_calls = data.get("calls")
    elif isinstance(data, list):
        raw_models = None
        raw_calls = data
    else:
        raise ValueError("Usage JSON must be a dict or a list of call objects.")

    grouped: dict[tuple[str, str], dict[str, Any]] = defaultdict(
        lambda: {"calls": 0, "input_tokens": 0, "output_tokens": 0, "cost_usd": 0.0}
    )

    if raw_models is not None:
        for row in raw_models:
            prov = str(row.get("provider") or "local")
            mod = str(row.get("model") or "deterministic-local")
            calls = int(row.get("calls", 0))
            in_tok = int(row.get("input_tokens", 0))
            out_tok = int(row.get("output_tokens", 0))
            if row.get("estimated_cost_usd") is not None and float(row["estimated_cost_usd"]) > 0:
                cost = float(row["estimated_cost_usd"])
            elif row.get("cost_usd") is not None and float(row["cost_usd"]) > 0:
                cost = float(row["cost_usd"])
            else:
                in_rate, out_rate = _lookup_rate(mod, custom_pricing)
                cost = (in_tok * in_rate + out_tok * out_rate) / 1_000_000.0
            agg = grouped[(prov, mod)]
            agg["calls"] += calls
            agg["input_tokens"] += in_tok
            agg["output_tokens"] += out_tok
            agg["cost_usd"] += cost
    elif raw_calls is not None:
        for c in raw_calls:
            prov = str(c.get("provider") or "local")
            mod = str(c.get("model") or "deterministic-local")
            in_tok = int(c.get("input_tokens", 0))
            out_tok = int(c.get("output_tokens", 0))
            if c.get("cost_usd") is not None and float(c["cost_usd"]) > 0:
                cost = float(c["cost_usd"])
            else:
                in_rate, out_rate = _lookup_rate(mod, custom_pricing)
                cost = (in_tok * in_rate + out_tok * out_rate) / 1_000_000.0
            agg = grouped[(prov, mod)]
            agg["calls"] += 1
            agg["input_tokens"] += in_tok
            agg["output_tokens"] += out_tok
            agg["cost_usd"] += cost

    if not grouped:
        grouped[("local", "deterministic-local")] = {
            "calls": 0,
            "input_tokens": 0,
            "output_tokens": 0,
            "cost_usd": 0.0,
        }

    if num_requests is None or num_requests <= 0:
        num_requests = 500

    rows_out = []
    tot_calls = 0
    tot_in = 0
    tot_out = 0
    tot_cost = 0.0
    for (prov, mod), agg in sorted(grouped.items()):
        t_tok = agg["input_tokens"] + agg["output_tokens"]
        rows_out.append(
            {
                "provider": prov,
                "model": mod,
                "calls": agg["calls"],
                "input_tokens": agg["input_tokens"],
                "output_tokens": agg["output_tokens"],
                "total_tokens": t_tok,
                "avg_tokens_per_request": t_tok / num_requests,
                "estimated_cost_usd": agg["cost_usd"],
                "estimated_cost_per_request_usd": agg["cost_usd"] / num_requests,
            }
        )
        tot_calls += agg["calls"]
        tot_in += agg["input_tokens"]
        tot_out += agg["output_tokens"]
        tot_cost += agg["cost_usd"]

    tot_tokens = tot_in + tot_out
    free_router_models = [
        f"{m['provider']}/{m['model']}"
        for m in rows_out
        if m["calls"] > 0 and m["total_tokens"] > 0 and m["estimated_cost_usd"] == 0.0
    ]
    if free_router_models:
        note = (
            "Free-tier / zero-cost router endpoint(s) with $0.00 billed cost: "
            + ", ".join(free_router_models)
            + "."
        )
        if note not in run_notes:
            run_notes.append(note)
    return {
        "num_requests": num_requests,
        "models": rows_out,
        "totals": {
            "calls": tot_calls,
            "input_tokens": tot_in,
            "output_tokens": tot_out,
            "total_tokens": tot_tokens,
            "avg_tokens_per_request": tot_tokens / num_requests,
            "estimated_cost_usd": tot_cost,
            "estimated_cost_per_request_usd": tot_cost / num_requests,
        },
        "notes": run_notes,
    }


def render_usage_markdown(summary: dict[str, Any]) -> str:
    n_req = summary["num_requests"]
    tot = summary["totals"]
    lines: list[str] = []
    lines.append("# Token Usage and Cost Report")
    lines.append("")
    lines.append(f"- **Requests in Run:** {n_req}")
    lines.append(f"- **Total Model Calls:** {tot['calls']:,}")
    lines.append(f"- **Total Input Tokens:** {tot['input_tokens']:,}")
    lines.append(f"- **Total Output Tokens:** {tot['output_tokens']:,}")
    lines.append(f"- **Total Tokens:** {tot['total_tokens']:,}")
    lines.append(f"- **Average Tokens per Request:** {tot['avg_tokens_per_request']:,.2f}")
    lines.append(f"- **Estimated Total Cost (USD):** ${tot['estimated_cost_usd']:.6f}")
    lines.append(f"- **Estimated Cost per Request (USD):** ${tot['estimated_cost_per_request_usd']:.6f}")
    lines.append("")
    lines.append("## Per-Model Breakdown")
    lines.append("")
    lines.append(
        "| Provider | Model | Calls | Input Tokens | Output Tokens | Total Tokens | Avg Tokens / Req | Est. Total Cost (USD) | Est. Cost / Req (USD) |"
    )
    lines.append("| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for m in summary["models"]:
        lines.append(
            f"| {m['provider']} | `{m['model']}` | {m['calls']:,} | {m['input_tokens']:,} | "
            f"{m['output_tokens']:,} | {m['total_tokens']:,} | {m['avg_tokens_per_request']:,.2f} | "
            f"${m['estimated_cost_usd']:.6f} | ${m['estimated_cost_per_request_usd']:.6f} |"
        )
    lines.append(
        f"| **Total** | **All Models** | **{tot['calls']:,}** | **{tot['input_tokens']:,}** | "
        f"**{tot['output_tokens']:,}** | **{tot['total_tokens']:,}** | **{tot['avg_tokens_per_request']:,.2f}** | "
        f"**${tot['estimated_cost_usd']:.6f}** | **${tot['estimated_cost_per_request_usd']:.6f}** |"
    )
    lines.append("")
    if summary.get("notes"):
        lines.append("## Notes")
        lines.append("")
        for note in summary["notes"]:
            lines.append(f"- {note}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def generate_usage_report(
    usage_json_path: Path,
    output_md_path: Path,
    num_requests: Optional[int] = None,
) -> dict[str, Any]:
    data = json.loads(usage_json_path.read_text(encoding="utf-8"))
    summary = aggregate_usage(data, num_requests_override=num_requests)
    md = render_usage_markdown(summary)
    output_md_path.parent.mkdir(parents=True, exist_ok=True)
    with output_md_path.open("w", encoding="utf-8", newline="\n") as f:
        f.write(md)
    return summary


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Format evaluation/usage_report.md from a JSON usage log.")
    parser.add_argument("--input", type=Path, required=True, help="Path to JSON usage log")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("code/evaluation/usage_report.md"),
        help="Path to write usage_report.md",
    )
    parser.add_argument("--num-requests", type=int, default=None, help="Override request count for per-request averages")
    args = parser.parse_args(argv)

    summary = generate_usage_report(args.input, args.output, num_requests=args.num_requests)
    tot = summary["totals"]
    print(
        f"Wrote usage report -> {args.output} "
        f"(requests={summary['num_requests']}, calls={tot['calls']}, tokens={tot['total_tokens']}, cost=${tot['estimated_cost_usd']:.6f})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
