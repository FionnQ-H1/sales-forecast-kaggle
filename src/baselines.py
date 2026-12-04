import pandas as pd

monthly = pd.read_csv("data/processed/monthly.csv", parse_dates=["month"])

sales = monthly.groupby("item")["sales"]
monthly["last_month"] = sales.shift(1)
monthly["last_year"] = sales.shift(12)

test = monthly[monthly["month"] >= "2017-01-01"]

for guess in ["last_month", "last_year"]:
    error = (test["sales"] - test[guess]).abs().mean()
    print(guess, round(error, 1))