from __future__ import annotations

import argparse
from typing import Any

from qai_hackathon.config import load_settings
from qai_hackathon.xpyq_la_client import LinearAlgebraAPIError, LinearAlgebraClient
from qai_hackathon.xpyq_la_config import get_base_url


def _client() -> LinearAlgebraClient:
    settings = load_settings()
    api_key = settings.xpyq_linear_algebra_key
    if not api_key:
        raise RuntimeError("Set XPYQ_LA_API_KEY or XPYQ_API_KEY in .env before running protected XpyQ LA calls.")
    return LinearAlgebraClient(api_key=api_key, base_url=settings.xpyq_la_base_url or get_base_url())


def health() -> dict[str, Any]:
    settings = load_settings()
    with LinearAlgebraClient(api_key=settings.xpyq_linear_algebra_key or "missing") as client:
        return client.health()


def run_minimal() -> None:
    try:
        with _client() as client:
            print("docs:", client.docs_url())
            print("health:", client.health())
            print("matmul:", client.matmul([[1, 2], [3, 4]], [[5, 6], [7, 8]]))
            print("inv:", client.inv([[4, 7], [2, 6]]))
            print("det:", client.det([[4, 7], [2, 6]]))
            print("rank:", client.rank([[1, 2], [2, 4]]))
    except LinearAlgebraAPIError as exc:
        print("API error:", exc.status_code, exc.message, exc.payload)
    except RuntimeError as exc:
        print(str(exc))


def run_all_calls() -> None:
    a = [[4, 7], [2, 6]]
    b = [[1, 2], [3, 4]]
    c = [[5, 6], [7, 8]]
    spd = [[4, 1], [1, 3]]
    rect = [[1, 2, 3], [4, 5, 6]]
    values = [10, 20, 30]
    rhs = [[1], [0]]

    try:
        with _client() as client:
            print("1 matmul", client.matmul(b, c))
            print("2 inv", client.inv(a))
            print("3 det", client.det(a))
            print("4 eig", client.eig(a))
            print("5 svd", client.svd(rect))
            print("6 solve", client.solve(a, rhs))
            print("7 transpose", client.transpose(rect))
            print("8 add", client.add(b, c))
            print("9 sub", client.sub(c, b))
            print("10 hadamard", client.hadamard(b, c))
            print("11 trace", client.trace(a))
            print("12 norm", client.norm(a))
            print("13 rank", client.rank([[1, 2], [2, 4]]))
            print("14 qr", client.qr(rect))
            print("15 cholesky", client.cholesky(spd))
            print("16 pinv", client.pinv(rect))
            print("17 reshape", client.reshape([[1, 2], [3, 4]], 1, 4))
            print("18 concat axis0", client.concat([[1, 2]], [[3, 4]], axis=0))
            print("19 diag", client.diag(values))
            print("20 scalar_mul", client.scalar_mul(b, 2.5))
    except LinearAlgebraAPIError as exc:
        print("API error:", exc.status_code, exc.message, exc.payload)
    except RuntimeError as exc:
        print(str(exc))


def run_portfolio_use_case() -> None:
    cov = [
        [0.10, 0.02, 0.01],
        [0.02, 0.08, 0.03],
        [0.01, 0.03, 0.09],
    ]
    weights = [[0.5, 0.3, 0.2]]

    with _client() as client:
        print("cov_inv", client.inv(cov))
        print("weighted", client.matmul(weights, cov))
        print("risk_trace", client.trace(cov))
        print("risk_norm", client.norm(cov))
        print("scaled", client.scalar_mul(cov, 0.5))


def run_solve_use_case() -> None:
    a = [[3, 1], [1, 2]]
    b = [[9], [8]]

    with _client() as client:
        print("solution", client.solve(a, b))
        print("determinant", client.det(a))
        print("rank", client.rank(a))
        print("transpose", client.transpose(a))


def run_factor_use_case() -> None:
    x = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 10],
    ]

    with _client() as client:
        print("svd", client.svd(x))
        print("qr", client.qr(x))
        print("pinv", client.pinv(x))
        print("diag", client.diag([1, 2, 3]))
        print("reshape", client.reshape([[1, 2], [3, 4]], 4, 1))
        print("concat", client.concat([[1], [2]], [[3], [4]], axis=1))


def main() -> None:
    parser = argparse.ArgumentParser(description="Run XpyQ Linear Algebra SDK examples.")
    parser.add_argument(
        "mode",
        nargs="?",
        choices=["minimal", "all", "portfolio", "solve", "factor"],
        default="minimal",
    )
    args = parser.parse_args()

    try:
        if args.mode == "minimal":
            run_minimal()
        elif args.mode == "all":
            run_all_calls()
        elif args.mode == "portfolio":
            run_portfolio_use_case()
        elif args.mode == "solve":
            run_solve_use_case()
        elif args.mode == "factor":
            run_factor_use_case()
    except LinearAlgebraAPIError as exc:
        print("API error:", exc.status_code, exc.message, exc.payload)
    except RuntimeError as exc:
        print(str(exc))


if __name__ == "__main__":
    main()
