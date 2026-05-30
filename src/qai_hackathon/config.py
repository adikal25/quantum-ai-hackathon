from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class Settings:
    ibm_quantum_token: str | None
    ibm_quantum_instance: str | None
    xpyq_api_key: str | None
    xpyq_api_base_url: str | None
    openai_api_key: str | None

    @property
    def has_ibm_quantum(self) -> bool:
        return bool(self.ibm_quantum_token)

    @property
    def has_xpyq(self) -> bool:
        return bool(self.xpyq_api_key and self.xpyq_api_base_url)


def load_settings() -> Settings:
    load_dotenv(PROJECT_ROOT / ".env")
    return Settings(
        ibm_quantum_token=os.getenv("IBM_QUANTUM_TOKEN") or None,
        ibm_quantum_instance=os.getenv("IBM_QUANTUM_INSTANCE") or None,
        xpyq_api_key=os.getenv("XPYQ_API_KEY") or None,
        xpyq_api_base_url=os.getenv("XPYQ_API_BASE_URL") or None,
        openai_api_key=os.getenv("OPENAI_API_KEY") or None,
    )
