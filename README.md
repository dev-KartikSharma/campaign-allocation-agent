# Campaign Allocation Agent

A hybrid **deterministic analytics + multimodal LLM** agent and standalone evaluator that recommends how a marketing agency should allocate remaining campaign budgets across 30 client campaigns and 500 decision requests.

Built for the **HackerRank Orchestrate (December 2026)** challenge — packaged here as a complete, runnable project with all agent code, tools, unit tests, evaluator, traces, and the synthetic dataset included.

---

## Features

- **Strict `as_of` Temporal Evidence Engine** (`code/tools/evidence.py`): Queries 8 SQLite databases with strict `delivery_date <= as_of`, `reported_on <= as_of`, and `effective_on <= as_of` cutoffs, selecting the latest snapshot per delivery/metric.
- **Exact Metric & Budget Allocation Solver** (`code/tools/metrics.py`): Computes primary/secondary metrics, pools multi-delivery A/B test arms, checks secondary metric limits and spend/fulfillment caps, and solves optimal budget allocation.
- **Question Constraint & Feasibility Parser** (`code/agent/constraints.py`): Extracts request-specific constraints (minimum outcomes, full-block requirements, shared caps, proposed A/B test costs, and review deadlines).
- **Multimodal Creative Inspection** (`code/agent/creative.py`): Analyzes ad copy, images, carousels, and video timestamp segments with persistent caching (`code/cache/creative_catalog.json`).
- **Deterministic Verification & Repair Guard** (`code/agent/guard.py`, `code/agent/pipeline.py`): Validates every LLM-synthesized plan against budget conservation, eligibility, caps, secondary limits, cutoffs, and JSON schema, with a 1-shot repair loop and deterministic fallback.
- **Standalone Evaluator & Usage Reporter** (`code/evaluation/`): Scores generated outputs against Contract, Evidence, Reasoning, and Decision rubrics and tracks token/USD usage.
- **Runs Offline or with Any Major LLM**: Works out of the box with **zero API keys** (`--mode deterministic`) or with Gemini, OpenAI, Anthropic, OpenRouter, or any OpenAI-compatible endpoint (`--mode llm`).

---

## Quick Start

### 1. Clone or Download

```bash
git clone https://github.com/dev-KartikSharma/campaign-allocation-agent.git
cd campaign-allocation-agent
```

### 2. Install Dependencies (Python 3.11+)

```bash
pip install -r code/requirements.txt
```

### 3. Run the Agent

**Option A — Deterministic Offline Mode (no API key required, $0.00 cost):**

```bash
python code/main.py --mode deterministic --requests dataset/marketing_requests.csv --output output.csv --dataset-dir dataset --traces-dir code/traces --usage-log code/evaluation/usage_log.json
```

**Option B — Hybrid LLM Mode (optional API key):**

Copy `.env.example` to `.env` and add one provider key (e.g., `GEMINI_API_KEY`, `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, or `OPENROUTER_API_KEY`), then run:

```bash
python code/main.py --mode llm --requests dataset/marketing_requests.csv --output output.csv --dataset-dir dataset --traces-dir code/traces --usage-log code/evaluation/usage_log.json
```

### 4. Run Tests & Evaluator

```bash
# Run unit & regression tests (validates 37/37 sample requests and invariants)
pytest code/tests/

# Run standalone evaluator on generated output.csv
python code/evaluation/main.py --requests dataset/marketing_requests.csv --output output.csv --dataset-dir dataset --report code/evaluation/evaluation.md --strict

# Generate token & cost report
python code/evaluation/usage_report.py --input code/evaluation/usage_log.json --output code/evaluation/usage_report.md --num-requests 500
```

---

## Project Structure

```text
campaign-allocation-agent/
├── .env.example                    # Template for optional LLM API keys
├── README.md                       # Project overview & quick start
├── problem_statement.md            # Full challenge specification & output contract
├── code/
│   ├── main.py                     # CLI entry point (generates output.csv, traces, usage log)
│   ├── requirements.txt            # Minimal dependencies (httpx, pillow, pytest)
│   ├── README.md                   # Detailed architecture & reproduction guide
│   ├── agent/
│   │   ├── llm.py                  # Provider-agnostic httpx LLM & Vision client
│   │   ├── creative.py             # Multimodal creative catalog & persistent cache
│   │   ├── constraints.py          # Request constraint & test feasibility parser
│   │   ├── guard.py                # Deterministic verification & guard checks
│   │   └── pipeline.py             # Hybrid pipeline with 1-shot repair, concurrency & resume
│   ├── tools/
│   │   ├── db.py                   # Read-only SQLite store for all 8 DBs + brief loader
│   │   ├── evidence.py             # as_of cutoff retrieval, A/B pooling, video timestamps
│   │   └── metrics.py              # Primary/secondary metrics & optimal budget solver
│   ├── evaluation/
│   │   ├── main.py                 # Standalone rubric evaluator -> evaluation.md
│   │   ├── usage_report.py         # Token & cost formatter -> usage_report.md
│   │   ├── evaluation.md           # Per-case evaluation verdicts
│   │   └── usage_report.md         # Token & cost summary
│   ├── tests/                      # Unit & pipeline regression tests
│   └── traces/                     # Per-case agent execution traces
└── dataset/
    ├── marketing_requests.csv      # 500 scored requests
    ├── sample_marketing_requests.csv & sample_output.csv  # 37 worked sample cases
    ├── campaign_briefs/            # Goals, audiences, budgets, and deadlines for 30 campaigns
    ├── media/                      # Creative image & video assets
    └── *.sqlite                    # 8 relational databases (ads, scopes, delivery, outcomes, secondary, limits, A/B tests, video segments)
```

---

## Documentation

- [`code/README.md`](./code/README.md) — Detailed agent design, CLI flags, guardrails, and cost/caching details
- [`problem_statement.md`](./problem_statement.md) — Complete task specification, metric definitions, and CSV/JSON output schema
