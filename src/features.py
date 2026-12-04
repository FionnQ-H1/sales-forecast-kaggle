import pandas as pd


def make_features(monthly):
    df = monthly.sort_values(["item", "month"])
    sales = df.groupby("item")["sales"]

    for n in [1, 2, 3, 12]:
        df[f"lag_{n}"] = sales.shift(n)

    df["avg_last_3"] = df[["lag_1", "lag_2", "lag_3"]].mean(axis=1)
    df["month_of_year"] = df["month"].dt.month
    return df.dropna(subset=["lag_12"])


if __name__ == "__main__":
    monthly = pd.read_csv("data/processed/monthly.csv", parse_dates=["month"])
    features = make_features(monthly)
    print(features.head().to_string())
    print(features.shape)