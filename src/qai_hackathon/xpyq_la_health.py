from __future__ import annotations

from qai_hackathon.xpyq_la_client import LinearAlgebraClient
from qai_hackathon.xpyq_la_config import get_base_url


def main() -> None:
    with LinearAlgebraClient(api_key="not-required-for-health", base_url=get_base_url(), timeout=10) as client:
        print("base_url:", client.config.base_url)
        print("docs:", client.docs_url())
        print("health:", client.health())
        print("service_info:", client.service_info())


if __name__ == "__main__":
    main()
