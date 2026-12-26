"""API dự đoán số chuyến taxi."""

import os
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from datetime import datetime

import joblib
import pandas as pd
from fastapi import FastAPI, Request
from pydantic import BaseModel, Field

from demand.data import FEATURES


class PredictRequest(BaseModel):
    zone_id: int = Field(ge=1, le=265, description="Mã khu vực TLC")
    pickup_hour: datetime
    lag_24h: float = Field(ge=0, description="Số chuyến cùng giờ hôm qua")
    lag_168h: float = Field(ge=0, description="Số chuyến cùng giờ tuần trước")


class PredictResponse(BaseModel):
    trips: float


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    # Nạp model lúc khởi động: thiếu model thì service dừng ngay, không đợi tới request đầu tiên.
    app.state.model = joblib.load(os.environ.get("MODEL_PATH", "artifacts/model.joblib"))
    yield


app = FastAPI(title="Taxi demand", lifespan=lifespan)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/predict")
def predict(body: PredictRequest, request: Request) -> PredictResponse:
    row = {
        "zone_id": body.zone_id,
        "hour": body.pickup_hour.hour,
        "day_of_week": body.pickup_hour.weekday(),
        "lag_24h": body.lag_24h,
        "lag_168h": body.lag_168h,
    }
    prediction = request.app.state.model.predict(pd.DataFrame([row])[FEATURES])
    return PredictResponse(trips=round(float(prediction[0]), 2))
