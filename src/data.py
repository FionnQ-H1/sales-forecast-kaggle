from pathlib import Path

import pandas as pd

RAW_PATH = Path("data/raw/train.csv")
MONTHLY_PATH = Path("data/processed/monthly.csv")


def make_monthly():
    daily = pd.read_csv(RAW_PATH, parse_dates=["date"])
    daily["month"] = daily["date"].dt.to_period("M").dt.to_timestamp()
    return daily.groupby(["item", "month"], as_index=False)["sales"].sum()


if __name__ == "__main__":
    monthly = make_monthly()
    MONTHLY_PATH.parent.mkdir(parents=True, exist_ok=True)
    monthly.to_csv(MONTHLY_PATH, index=False)
    print(monthly.head())
    print(monthly.shape)