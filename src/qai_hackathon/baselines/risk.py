from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.metrics import classification_report


def synthetic_transactions(seed: int = 11, n_rows: int = 500) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    normal_amount = rng.lognormal(mean=3.2, sigma=0.6, size=n_rows)
    account_age_days = rng.integers(5, 2500, size=n_rows)
    tx_per_hour = rng.poisson(2, size=n_rows)
    fraud = rng.random(n_rows) < 0.06
    normal_amount[fraud] *= rng.uniform(5, 20, size=fraud.sum())
    account_age_days[fraud] = rng.integers(1, 60, size=fraud.sum())
    tx_per_hour[fraud] += rng.integers(5, 20, size=fraud.sum())
    return pd.DataFrame(
        {
            "amount": normal_amount,
            "account_age_days": account_age_days,
            "tx_per_hour": tx_per_hour,
            "is_fraud": fraud.astype(int),
        }
    )


def train_anomaly_baseline(data: pd.DataFrame) -> tuple[IsolationForest, np.ndarray]:
    features = data[["amount", "account_age_days", "tx_per_hour"]]
    model = IsolationForest(contamination=0.06, random_state=42)
    predictions = model.fit_predict(features)
    predicted_fraud = (predictions == -1).astype(int)
    return model, predicted_fraud


def run() -> str:
    data = synthetic_transactions()
    _, predicted_fraud = train_anomaly_baseline(data)
    report = classification_report(data["is_fraud"], predicted_fraud, digits=3)
    print("Classical fraud/anomaly baseline:")
    print(report)
    return report


if __name__ == "__main__":
    run()
