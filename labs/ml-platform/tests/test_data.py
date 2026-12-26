import pandas as pd
from conftest import MONTHS

from demand.data import add_features, hourly_demand, split_by_time


def test_every_zone_has_every_hour(trips):
    demand = hourly_demand(trips, MONTHS)
    assert demand.groupby("zone_id").size().to_dict() == {7: 31 * 24, 41: 31 * 24}
    assert demand["trips"].sum() == len(trips)


def test_trips_outside_the_month_are_dropped(trips):
    stray = pd.DataFrame({"pickup_at": [pd.Timestamp("2009-01-01 10:00")], "zone_id": [7]})
    demand = hourly_demand(pd.concat([trips, stray]), MONTHS)
    assert demand["pickup_hour"].min() == pd.Timestamp("2020-01-01")
    assert demand["trips"].sum() == len(trips)


def test_lags_come_from_the_same_zone_in_the_past(trips):
    demand = hourly_demand(trips, MONTHS)
    row = add_features(demand).query("zone_id == 41").iloc[0]
    lookup = demand.set_index(["zone_id", "pickup_hour"])["trips"]
    assert row["lag_24h"] == lookup[(41, row["pickup_hour"] - pd.Timedelta(hours=24))]
    assert row["lag_168h"] == lookup[(41, row["pickup_hour"] - pd.Timedelta(hours=168))]


def test_split_keeps_the_last_days_for_testing(trips):
    train_set, test_set = split_by_time(add_features(hourly_demand(trips, MONTHS)))
    assert train_set["pickup_hour"].max() < test_set["pickup_hour"].min()
    assert test_set["pickup_hour"].dt.date.nunique() == 7
