"""Tải dữ liệu chuyến taxi và gộp thành nhu cầu theo khu vực, theo giờ."""

import shutil
import urllib.request
from pathlib import Path

import pandas as pd

URL = "https://github.com/DataTalksClub/nyc-tlc-data/releases/download/green/{name}"
FEATURES = ["zone_id", "hour", "day_of_week", "lag_24h", "lag_168h"]
TARGET = "trips"


def download_month(month: str, raw_dir: Path) -> Path:
    """Tải file của một tháng (dạng YYYY-MM) nếu chưa có trên máy."""
    name = f"green_tripdata_{month}.csv.gz"
    path = raw_dir / name
    if path.exists():
        return path
    raw_dir.mkdir(parents=True, exist_ok=True)
    partial = path.with_suffix(".part")
    with urllib.request.urlopen(URL.format(name=name), timeout=60) as response:
        with partial.open("wb") as file:
            shutil.copyfileobj(response, file)
    partial.rename(path)
    return path


def load_trips(paths: list[Path]) -> pd.DataFrame:
    columns = ["lpep_pickup_datetime", "PULocationID"]
    frames = [
        pd.read_csv(path, usecols=columns, parse_dates=["lpep_pickup_datetime"]) for path in paths
    ]
    trips = pd.concat(frames, ignore_index=True)
    return trips.rename(columns={"lpep_pickup_datetime": "pickup_at", "PULocationID": "zone_id"})


def hourly_demand(trips: pd.DataFrame, months: list[str], top_zones: int = 30) -> pd.DataFrame:
    """Đếm số chuyến của từng khu vực trong từng giờ. Giờ không có chuyến nào được ghi là 0."""
    start = pd.Timestamp(min(months))
    end = pd.Timestamp(max(months)) + pd.offsets.MonthBegin(1)
    # File gốc lẫn một ít chuyến có ngày sai, nằm ngoài tháng của file.
    trips = trips[(trips["pickup_at"] >= start) & (trips["pickup_at"] < end)]
    zones = trips["zone_id"].value_counts().head(top_zones).index
    trips = trips[trips["zone_id"].isin(zones)]

    hours = pd.date_range(start, end, freq="h", inclusive="left")
    grid = pd.MultiIndex.from_product([sorted(zones), hours], names=["zone_id", "pickup_hour"])
    counts = trips.groupby(["zone_id", trips["pickup_at"].dt.floor("h")]).size()
    counts.index.names = ["zone_id", "pickup_hour"]
    return counts.reindex(grid, fill_value=0).rename(TARGET).reset_index()


def add_features(demand: pd.DataFrame) -> pd.DataFrame:
    """Thêm feature. Chỉ dùng thông tin đã biết trước giờ cần dự đoán ít nhất 24 giờ."""
    table = demand.sort_values(["zone_id", "pickup_hour"]).copy()
    table["hour"] = table["pickup_hour"].dt.hour
    table["day_of_week"] = table["pickup_hour"].dt.day_of_week
    by_zone = table.groupby("zone_id")[TARGET]
    table["lag_24h"] = by_zone.shift(24)
    table["lag_168h"] = by_zone.shift(168)
    return table.dropna(subset=["lag_24h", "lag_168h"]).reset_index(drop=True)


def split_by_time(table: pd.DataFrame, test_days: int = 7) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Giữ các ngày cuối làm tập test. Chia ngẫu nhiên sẽ làm lộ tương lai vào tập train."""
    last_day = table["pickup_hour"].max().normalize()
    cutoff = last_day - pd.Timedelta(days=test_days - 1)
    return table[table["pickup_hour"] < cutoff], table[table["pickup_hour"] >= cutoff]
