import numpy as np
import pandas as pd
import pytest

MONTHS = ["2020-01"]


@pytest.fixture(scope="session")
def trips() -> pd.DataFrame:
    """Chuyến đi giả lập: khu vực 7 đông vào buổi tối, khu vực 41 vắng."""
    rng = np.random.default_rng(0)
    hours = pd.date_range("2020-01-01", "2020-02-01", freq="h", inclusive="left")
    evening = (hours.hour >= 17) & (hours.hour <= 21)
    rows = []
    for zone_id, quiet, busy in [(7, 5, 30), (41, 1, 3)]:
        counts = rng.poisson(np.where(evening, busy, quiet))
        rows.append(pd.DataFrame({"pickup_at": hours.repeat(counts), "zone_id": zone_id}))
    return pd.concat(rows, ignore_index=True)
