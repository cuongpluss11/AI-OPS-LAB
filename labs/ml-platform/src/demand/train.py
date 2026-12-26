"""Train model và so sánh với baseline "giống giờ này tuần trước"."""

import argparse
import json
from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error

from demand.data import (
    FEATURES,
    TARGET,
    add_features,
    download_month,
    hourly_demand,
    load_trips,
    split_by_time,
)

SEED = 42


def train(train_set: pd.DataFrame) -> HistGradientBoostingRegressor:
    model = HistGradientBoostingRegressor(loss="poisson", random_state=SEED)
    return model.fit(train_set[FEATURES], train_set[TARGET])


def evaluate(model: HistGradientBoostingRegressor, test_set: pd.DataFrame) -> dict[str, float]:
    actual = test_set[TARGET]
    return {
        "mae_model": round(mean_absolute_error(actual, model.predict(test_set[FEATURES])), 4),
        "mae_baseline": round(mean_absolute_error(actual, test_set["lag_168h"]), 4),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--months", nargs="+", default=["2020-01", "2020-02"])
    parser.add_argument("--raw-dir", type=Path, default=Path("data/raw"))
    parser.add_argument("--out", type=Path, default=Path("artifacts"))
    args = parser.parse_args()

    trips = load_trips([download_month(month, args.raw_dir) for month in args.months])
    table = add_features(hourly_demand(trips, args.months))
    train_set, test_set = split_by_time(table)
    model = train(train_set)
    metrics = {
        "months": args.months,
        "train_rows": len(train_set),
        "test_rows": len(test_set),
        **evaluate(model, test_set),
    }

    args.out.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, args.out / "model.joblib")
    (args.out / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n")
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
