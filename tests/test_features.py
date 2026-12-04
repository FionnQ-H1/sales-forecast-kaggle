import pandas as pd

from src.features import make_features


def make_sales():
    months = pd.date_range("2013-01-01", periods=24, freq="MS")
    return pd.DataFrame({"item": 1, "month": months, "sales": range(1, 25)})


def test_lags_use_the_right_months():
    dec_2014 = make_features(make_sales()).iloc[-1]
    assert dec_2014["lag_1"] == 23
    assert dec_2014["lag_12"] == 12


def test_features_ignore_current_month():
    sales = make_sales()
    before = make_features(sales).iloc[-1]

    sales.loc[23, "sales"] = 9999
    after = make_features(sales).iloc[-1]

    assert before.drop("sales").equals(after.drop("sales"))