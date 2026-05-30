# Setup Checklist

## Local

- [ ] Create virtual environment.
- [ ] Install `requirements.txt`.
- [ ] Register the Jupyter kernel.
- [ ] Copy `.env.example` to `.env`.
- [ ] Run `python -m qai_hackathon.smoke_test`.
- [ ] Run `python -m qai_hackathon.xpyq_la_health`.
- [ ] Add `XPYQ_LA_API_KEY` to `.env`.
- [ ] Run `python -m qai_hackathon.xpyq_la_examples`.
- [ ] Run `python -m qai_hackathon.xpyq_la_examples all`.
- [ ] Run `python -m qai_hackathon.xpyq_la_examples portfolio`.
- [ ] Run `python -m qai_hackathon.xpyq_la_examples solve`.
- [ ] Run `python -m qai_hackathon.xpyq_la_examples factor`.
- [ ] Open `notebooks/00_local_baselines.ipynb` in JupyterLab.

## Event Access

- [ ] Join the event Slack.
- [ ] Download official prep materials and baseline notebooks.
- [ ] Add IBM Quantum token to `.env`, if provided.
- [ ] Add XpyQ API credentials to `.env`, if provided.
- [ ] Confirm any NDA/IP agreement required by organizers.
- [ ] Choose a track and define the first metric you will benchmark against a classical baseline.

## Submission Readiness

- [ ] Keep a runnable demo command in this README.
- [ ] Save plots or metrics under `reports/`.
- [ ] Document what is classical, quantum, hybrid, or accelerated.
- [ ] Document any credentials or services required to reproduce the demo.
