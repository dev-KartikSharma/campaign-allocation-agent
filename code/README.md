# Campaign Budget Review Agent — HackerRank Orchestrate · December 2026

A hybrid **deterministic analytics + multimodal LLM** agent and standalone evaluator for reviewing 30 client marketing campaigns across 500 scored budget-allocation requests.

## Architecture Overview

```text
code/
├── main.py                       # Production CLI entry point (generates output.csv, traces, usage_log.json)
├── requirements.txt              # Minimal dependencies (httpx, pillow, pytest)
├── agent/
│   ├── llm.py                    # Provider-agnostic httpx LLM & Vision client (Gemini/OpenAI/Anthropic/OpenRouter/OpenAI-compat)
│   ├── creative.py               # Multimodal creative catalog & persistent per-media-path cache (code/cache/creative_catalog.json)
│   ├── constraints.py            # Question constraint & feasibility parser (min outcomes, full-block, shared caps, test pricing/deadlines)
│   ├── guard.py                  # Deterministic verification & guard checks (budget, cutoff, caps, secondary limits, schema)
│   └── pipeline.py               # Hybrid agent pipeline with 1-shot LLM repair loop, concurrency, resume, and per-case traces
├── tools/
│   ├── db.py                     # Read-only SQLite DatasetStore for all 8 DBs + campaign brief loader + carousel media_path splitter
│   ├── evidence.py               # Strict as_of cutoff retrieval, latest snapshot selection, multi-delivery A/B pooling, video timestamps
│   └── metrics.py                # Exact primary/secondary metric math, signed contribution extraction, and optimal budget allocation solver
├── evaluation/
│   ├── main.py                   # Standalone evaluator checking Contract, Evidence, Reasoning, and Decision rubrics -> evaluation.md
│   ├── usage_report.py           # Token usage & USD cost report formatter -> usage_report.md
│   ├── evaluation.md             # Per-case evaluation verdicts for the scored run
│   └── usage_report.md           # Token & cost report for the scored run
└── tests/
    └── test_tools.py             # Unit tests validating 37/37 exact match on sample_output.csv and 500/500 invariants
```

## Setup

1. Install Python 3.11+ and dependencies:

```bash
pip install -r code/requirements.txt
```

2. (Optional, for `--mode llm`) Configure one API key via environment variable or a local `.env` file (keep `.env` out of version control and `code.zip`):

| Provider | Environment Variable(s) | Default Model |
| --- | --- | --- |
| `gemini` | `GEMINI_API_KEY` or `GOOGLE_API_KEY` | `gemini-3.5-flash-lite` |
| `openai` | `OPENAI_API_KEY` | `gpt-4o-mini` |
| `anthropic` | `ANTHROPIC_API_KEY` | `claude-3-5-haiku-latest` |
| `openrouter` | `OPENROUTER_API_KEY` | `google/gemini-2.5-flash` |
| `openai_compat` | `OPENAI_BASE_URL` (+ optional `OPENAI_API_KEY`) | `gpt-4o-mini` |

## Single Command to Reproduce `output.csv`

Run from the repository root (with `dataset/` intact):

```bash
# Auto-detects LLM provider from env/.env (or falls back to deterministic offline mode if no key is set)
python code/main.py --requests dataset/marketing_requests.csv --output output.csv --dataset-dir dataset --traces-dir code/traces --usage-log code/evaluation/usage_log.json
```

Useful modes:
- **Deterministic offline run (0 API calls, reproducible):**
  ```bash
  python code/main.py --mode deterministic --requests dataset/marketing_requests.csv --output output.csv --dataset-dir dataset --traces-dir code/traces --usage-log code/evaluation/usage_log.json
  ```
- **Explicit LLM run with provider/model/concurrency/resume:**
  ```bash
  python code/main.py --mode llm --provider gemini --model gemini-2.5-flash --concurrency 8 --resume --requests dataset/marketing_requests.csv --output output.csv
  ```

## Running the Evaluator and Usage Report

```bash
# Generate evaluation/evaluation.md (1 verdict per scored case_id)
python code/evaluation/main.py --requests dataset/marketing_requests.csv --output output.csv --dataset-dir dataset --report code/evaluation/evaluation.md --strict

# Generate evaluation/usage_report.md from usage_log.json
python code/evaluation/usage_report.py --input code/evaluation/usage_log.json --output code/evaluation/usage_report.md --num-requests 500
```

## How Comparisons, Guards, and Costs Work

- **Strict `as_of` cutoff:** Every query filters `delivery_date <= as_of`, `reported_on <= as_of`, and active `ad_limits.effective_on <= as_of`, selecting the latest snapshot per `(delivery_id, event/metric)`.
- **Completed & Proposed A/B Comparisons:** Multi-delivery A/B arms are pooled before computing primary and secondary metrics. Proposed tests compute `estimated_cost_usd = 2 * per_arm_cost + one_time_fees`, compare against `available_for_test_usd = unallocated_budget_usd` (rollout allocations only), and evaluate deadline feasibility when a review date is stated.
- **Deterministic Verification & Guard Loop:** Every LLM-synthesized plan is validated against budget conservation, scope eligibility, spend caps, shared caps, secondary limits, `as_of` cutoffs, and JSON `null` vs `0` semantics. Any failure triggers a targeted 1-shot repair call; if still failing a hard check, verified deterministic allocations and metrics are enforced.
- **Caching & Cost Efficiency:** Unique creative media assets (~80 across all 500 cases) are analyzed once and cached in `code/cache/creative_catalog.json`. Using `temperature=0.0` minimizes nondeterminism, while `--mode deterministic` is 100% deterministic at $0.00 cost.
