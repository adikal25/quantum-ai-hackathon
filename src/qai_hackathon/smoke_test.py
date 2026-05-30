from __future__ import annotations

from qai_hackathon.baselines.portfolio import run as run_portfolio
from qai_hackathon.baselines.quantum import run as run_quantum
from qai_hackathon.baselines.risk import run as run_risk
from qai_hackathon.config import load_settings
from qai_hackathon.xpyq_la_config import get_base_url


def main() -> None:
    settings = load_settings()
    print("Credential status:")
    print(f"- IBM Quantum token configured: {settings.has_ibm_quantum}")
    print(f"- XpyQ API configured: {settings.has_xpyq}")
    print(f"- XpyQ Linear Algebra key configured: {settings.has_xpyq_linear_algebra}")
    print(f"- XpyQ Linear Algebra base URL: {settings.xpyq_la_base_url or get_base_url()}")
    print()
    run_quantum()
    print()
    run_portfolio()
    print()
    run_risk()
    print("Smoke test complete.")


if __name__ == "__main__":
    main()
