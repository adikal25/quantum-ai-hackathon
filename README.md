# Quantum AI Hackathon Local Workspace

Local setup for the Luma event: "QUANTUM AI HACKATHON 1.0 - AI agents meet qubits, powered by XpyQ".

The public event page says participants should arrive with:

- Environment configured.
- First baseline ready to run.
- Access details for XpyQ Cloud, IBM Quantum credits/endpoints, and track resources from Slack.
- A working prototype direction for one of the tracks.

This workspace prepares the local pieces from the public event page and the provided `info/` folder.

The `info/` folder contains the XpyQ Linear Algebra SDK bundle:

- `info/config.py`: internal XpyQ Linear Algebra base URL.
- `info/la_client.py`: original SDK client.
- `info/test_app.py`: original example runner.
- `info/requirements copy.txt`: SDK dependency list.
- `info/xpyq_sdk_readme.pdf.pdf`: SDK usage guide.

The SDK has been integrated into this project under `src/qai_hackathon/` so it can be used from scripts and notebooks without editing files inside `info/`.

## Quick Start

Prerequisites:

- Python 3.11 or newer.
- `uv` installed.

From a fresh checkout/folder:

```bash
cd ~/Desktop/quantum-ai-hackathon
uv venv --python python3
source .venv/bin/activate
uv pip install -r requirements.txt
python -m ipykernel install --user --name quantum-ai-hackathon --display-name "Python (quantum-ai-hackathon)"
cp .env.example .env
python -m qai_hackathon.smoke_test
```

If `.env` already exists, do not overwrite it. Instead, make sure it contains the variables shown in `.env.example`.

Optional:

```bash
jupyter lab
```

Use the `Python (quantum-ai-hackathon)` kernel in notebooks.

## XpyQ Linear Algebra Setup

The SDK endpoint from `info/config.py` is already configured as:

```text
https://yihcbkt55p.us-west-2.awsapprunner.com
```

Check that the public endpoint is reachable:

```bash
cd ~/Desktop/quantum-ai-hackathon
source .venv/bin/activate
python -m qai_hackathon.xpyq_la_health
```

Expected output includes:

```text
health: {'status': 'ok'}
service_info: {'service': 'linear-algebra-api', 'docs': '/docs', 'operations': 20, 'auth': 'x-api-key'}
```

Protected matrix operations require an API key. Add it to `.env`:

```env
XPYQ_LA_API_KEY=your_real_key_here
```

Then run the minimal protected SDK test:

```bash
python -m qai_hackathon.xpyq_la_examples
```

Run every SDK operation from the PDF:

```bash
python -m qai_hackathon.xpyq_la_examples all
```

Run the three PDF use cases:

```bash
python -m qai_hackathon.xpyq_la_examples portfolio
python -m qai_hackathon.xpyq_la_examples solve
python -m qai_hackathon.xpyq_la_examples factor
```

If organizers give a different endpoint, set:

```env
XPYQ_LA_BASE_URL=https://their-endpoint.example.com
```

## Credentials

Private credentials should go in `.env`, which is intentionally gitignored:

- `IBM_QUANTUM_TOKEN`: IBM Quantum token, if provided.
- `IBM_QUANTUM_INSTANCE`: Optional IBM Cloud CRN or instance string, if provided.
- `XPYQ_API_KEY`: XpyQ Cloud/API key, if provided by organizers.
- `XPYQ_API_BASE_URL`: XpyQ API base URL, if provided.
- `XPYQ_LA_API_KEY`: XpyQ Linear Algebra SDK key from the `info/` bundle.
- `XPYQ_LA_BASE_URL`: Optional Linear Algebra endpoint override. Defaults to the endpoint in `info/config.py`.
- `OPENAI_API_KEY`: Optional, only if your project uses OpenAI APIs.

Do not paste secrets into notebooks or committed code.

## Starter Baselines

Run all local smoke checks. These do not require private API keys:

```bash
python -m qai_hackathon.smoke_test
```

Verify the public XpyQ Linear Algebra service metadata:

```bash
python -m qai_hackathon.xpyq_la_health
```

Run the XpyQ Linear Algebra protected minimal test after adding the real API key to `.env`:

```bash
python -m qai_hackathon.xpyq_la_examples
```

Run every SDK call from the PDF:

```bash
python -m qai_hackathon.xpyq_la_examples all
```

Run the PDF use cases:

```bash
python -m qai_hackathon.xpyq_la_examples portfolio
python -m qai_hackathon.xpyq_la_examples solve
python -m qai_hackathon.xpyq_la_examples factor
```

Run individual baselines:

```bash
python -m qai_hackathon.baselines.portfolio
python -m qai_hackathon.baselines.quantum
python -m qai_hackathon.baselines.risk
```

## Notebook Usage

Start JupyterLab:

```bash
cd ~/Desktop/quantum-ai-hackathon
source .venv/bin/activate
jupyter lab
```

Open `notebooks/00_local_baselines.ipynb` and use the `Python (quantum-ai-hackathon)` kernel.

## Track Mapping

- Trading & Execution: extend `src/qai_hackathon/baselines/portfolio.py` with execution costs, slippage, and order simulation.
- Portfolio & Alpha: use the included mean-variance optimizer as a classical baseline.
- Risk, Fraud & Compliance: use the included anomaly detection baseline as a starting point.
- Applied AI & Agentic Systems: add retrieval, planning, or workflow tools around the baseline scripts and notebooks.

## Private Materials Still Needed

The `info/` folder includes the XpyQ Linear Algebra SDK bundle and has been wired into this project as `qai_hackathon.xpyq_la_client`. The remaining private material is the real API key. Put it in `.env` as `XPYQ_LA_API_KEY=...` before running protected calls.

The Luma page also states that prep materials, environment setup instructions, track briefs, baseline notebooks, API details, and access details are distributed via Slack. Once those arrive, copy relevant notebooks into `notebooks/`, put credentials in `.env`, and update `requirements.txt` if they require additional packages.

## Troubleshooting

If `python -m qai_hackathon...` cannot import the package, reinstall it normally:

```bash
uv pip install -r requirements.txt
```

If `xpyq_la_examples` says an API key is missing, add `XPYQ_LA_API_KEY` to `.env`.

If the health check cannot resolve the host, check network access and retry:

```bash
python -m qai_hackathon.xpyq_la_health
```
