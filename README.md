# Quantum AI Hackathon Local Workspace

Local setup for the Luma event: "QUANTUM AI HACKATHON 1.0 - AI agents meet qubits, powered by XpyQ".

The public event page says participants should arrive with:

- Environment configured.
- First baseline ready to run.
- Access details for XpyQ Cloud, IBM Quantum credits/endpoints, and track resources from Slack.
- A working prototype direction for one of the tracks.

This workspace prepares the local pieces that can be set up without private Slack/API access.

## Quick Start

```bash
cd ~/Desktop/quantum-ai-hackathon
uv venv --python python3
source .venv/bin/activate
uv pip install -r requirements.txt
python -m ipykernel install --user --name quantum-ai-hackathon --display-name "Python (quantum-ai-hackathon)"
cp .env.example .env
python -m qai_hackathon.smoke_test
```

Optional:

```bash
jupyter lab
```

Use the `Python (quantum-ai-hackathon)` kernel in notebooks.

## Credentials

Private credentials should go in `.env`, which is intentionally gitignored:

- `IBM_QUANTUM_TOKEN`: IBM Quantum token, if provided.
- `IBM_QUANTUM_INSTANCE`: Optional IBM Cloud CRN or instance string, if provided.
- `XPYQ_API_KEY`: XpyQ Cloud/API key, if provided by organizers.
- `XPYQ_API_BASE_URL`: XpyQ API base URL, if provided.
- `OPENAI_API_KEY`: Optional, only if your project uses OpenAI APIs.

Do not paste secrets into notebooks or committed code.

## Starter Baselines

Run all local smoke checks:

```bash
python -m qai_hackathon.smoke_test
```

Run individual baselines:

```bash
python -m qai_hackathon.baselines.portfolio
python -m qai_hackathon.baselines.quantum
python -m qai_hackathon.baselines.risk
```

## Track Mapping

- Trading & Execution: extend `src/qai_hackathon/baselines/portfolio.py` with execution costs, slippage, and order simulation.
- Portfolio & Alpha: use the included mean-variance optimizer as a classical baseline.
- Risk, Fraud & Compliance: use the included anomaly detection baseline as a starting point.
- Applied AI & Agentic Systems: add retrieval, planning, or workflow tools around the baseline scripts and notebooks.

## Private Materials Still Needed

The Luma page states that prep materials, environment setup instructions, track briefs, baseline notebooks, API details, and access details are distributed via Slack. Once those arrive, copy relevant notebooks into `notebooks/`, put credentials in `.env`, and update `requirements.txt` if they require additional packages.
