import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/raw/train.csv", parse_dates=["date"])

print(df.sample(5))
print("rows:", len(df))
print("missing values:", df.isna().sum().sum())
print("stores:", df["store"].nunique(), "items:", df["item"].nunique())
print(df.groupby(df["date"].dt.year)["sales"].sum())
print(df.groupby(df["date"].dt.month)["sales"].mean().round(1))

df.groupby(df["date"].dt.to_period("M"))["sales"].sum().plot(title="Total sales per month")
plt.show()
