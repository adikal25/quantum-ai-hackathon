# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Environment Setup

Requires Python 3.11+ and `uv`.

```bash
uv venv --python python3
source .venv/bin/activate
uv pip install -r requirements.txt
python -m ipykernel install --user --name quantum-ai-hackathon --display-name "Python (quantum-ai-hackathon)"
cp .env.example .env  # only if .env does not already exist
```

The package is installed in editable mode via `pyproject.toml` (`src/` layout). If imports fail, re-run `uv pip install -r requirements.txt`.

## Common Commands

```bash
# Verify credentials and run all local baselines (no API key needed)
python -m qai_hackathon.smoke_test

# Check XpyQ LA service is reachable (no API key needed)
python -m qai_hackathon.xpyq_la_health

# Run individual baselines
python -m qai_hackathon.baselines.portfolio
python -m qai_hackathon.baselines.quantum
python -m qai_hackathon.baselines.risk

# XpyQ Linear Algebra SDK examples (requires XPYQ_LA_API_KEY in .env)
python -m qai_hackathon.xpyq_la_examples            # minimal test
python -m qai_hackathon.xpyq_la_examples all        # all 20 operations
python -m qai_hackathon.xpyq_la_examples portfolio  # covariance/weights use case
python -m qai_hackathon.xpyq_la_examples solve      # linear system use case
python -m qai_hackathon.xpyq_la_examples factor     # matrix factorization use case

# JupyterLab
jupyter lab
```

## Architecture

### Package layout (`src/qai_hackathon/`)

| Module | Purpose |
|---|---|
| `config.py` | Loads `.env` into a frozen `Settings` dataclass; single source of truth for all credentials |
| `xpyq_la_config.py` | Resolves the XpyQ LA base URL (`XPYQ_LA_BASE_URL` env var or hardcoded default) |
| `xpyq_la_client.py` | `LinearAlgebraClient` — thin HTTP wrapper around the remote XpyQ LA REST API (20 matrix operations over `/v1/`) |
| `xpyq_la_health.py` | CLI for unauthenticated health/service-info check |
| `xpyq_la_examples.py` | CLI demonstrating every SDK call; modes: `minimal`, `all`, `portfolio`, `solve`, `factor` |
| `smoke_test.py` | Runs all three baselines and prints credential status; no external API keys required |
| `baselines/portfolio.py` | Mean-variance (max-Sharpe) optimizer on synthetic returns — classical baseline for Trading/Portfolio tracks |
| `baselines/quantum.py` | Bell-state simulator via local Qiskit statevector — classical baseline for Quantum track |
| `baselines/risk.py` | Isolation Forest anomaly detector on synthetic transactions — classical baseline for Risk/Fraud track |

### Credential flow

`config.py:load_settings()` reads `.env` once and returns a `Settings` object. All scripts call this at startup. `Settings.xpyq_linear_algebra_key` falls back from `XPYQ_LA_API_KEY` → `XPYQ_API_KEY`, so either key name works for the SDK.

### XpyQ LA client

`LinearAlgebraClient` uses a `requests.Session`, sends `x-api-key` header on all protected calls, and validates matrix shapes locally before hitting the API. It is a context manager (`with LinearAlgebraClient(...) as client:`). Public endpoints (`/health`, `/`, `/openapi.json`) do not require the API key.

### Track starting points

- **Trading & Execution**: extend `baselines/portfolio.py` with slippage and order simulation.
- **Portfolio & Alpha**: the mean-variance optimizer in `baselines/portfolio.py` is the classical baseline.
- **Risk, Fraud & Compliance**: the Isolation Forest in `baselines/risk.py` is the classical baseline.
- **Applied AI & Agentic Systems**: add retrieval or planning wrappers around the existing baseline scripts.

## Credentials (`.env`)

| Variable | Purpose |
|---|---|
| `XPYQ_LA_API_KEY` | XpyQ Linear Algebra SDK key (required for protected calls) |
| `XPYQ_LA_BASE_URL` | Override the LA endpoint (optional; defaults to the hardcoded AWS URL) |
| `IBM_QUANTUM_TOKEN` | IBM Quantum access token (optional) |
| `IBM_QUANTUM_INSTANCE` | IBM Cloud CRN or instance string (optional) |
| `XPYQ_API_KEY` | XpyQ Cloud API key (optional; also accepted as fallback LA key) |
| `XPYQ_API_BASE_URL` | XpyQ Cloud base URL (optional) |
| `OPENAI_API_KEY` | Only needed if a solution uses OpenAI APIs (optional) |

`.env` is gitignored. Never commit credentials.

## Outputs

- Save plots and metrics under `reports/`.
- Notebooks go in `notebooks/`; use the `Python (quantum-ai-hackathon)` kernel.
- The `info/` folder is read-only reference material (original SDK bundle from organizers); do not modify it.
