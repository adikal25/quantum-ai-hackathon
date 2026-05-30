from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.optimize import minimize


def synthetic_returns(seed: int = 7, periods: int = 252) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    tickers = ["SPY", "QQQ", "TLT", "GLD", "BTC"]
    annual_returns = np.array([0.09, 0.13, 0.035, 0.06, 0.22])
    annual_vols = np.array([0.16, 0.22, 0.12, 0.18, 0.65])
    daily_mu = annual_returns / 252
    daily_sigma = annual_vols / np.sqrt(252)
    samples = rng.normal(daily_mu, daily_sigma, size=(periods, len(tickers)))
    return pd.DataFrame(samples, columns=tickers)


def max_sharpe_weights(returns: pd.DataFrame, risk_free_rate: float = 0.0) -> pd.Series:
    mu = returns.mean().to_numpy() * 252
    cov = returns.cov().to_numpy() * 252
    n_assets = len(mu)

    def negative_sharpe(weights: np.ndarray) -> float:
        portfolio_return = float(weights @ mu)
        portfolio_vol = float(np.sqrt(weights @ cov @ weights))
        if portfolio_vol == 0:
            return 1e9
        return -((portfolio_return - risk_free_rate) / portfolio_vol)

    result = minimize(
        negative_sharpe,
        x0=np.full(n_assets, 1 / n_assets),
        bounds=[(0.0, 1.0)] * n_assets,
        constraints={"type": "eq", "fun": lambda w: np.sum(w) - 1.0},
        method="SLSQP",
    )
    if not result.success:
        raise RuntimeError(result.message)
    return pd.Series(result.x, index=returns.columns, name="weight")


def run() -> pd.Series:
    returns = synthetic_returns()
    weights = max_sharpe_weights(returns)
    print("Classical portfolio baseline weights:")
    print(weights.round(4).to_string())
    return weights


if __name__ == "__main__":
    run()
