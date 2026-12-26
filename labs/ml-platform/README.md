# Lab: ML Platform

Dự báo số chuyến taxi xanh ở New York theo khu vực và theo giờ, trước 24 giờ.

Dữ liệu là bản [NYC TLC do DataTalksClub lưu lại](https://github.com/DataTalksClub/nyc-tlc-data). MLOps Zoomcamp cũng dùng dữ liệu taxi nhưng cho bài toán khác (thời gian chuyến đi), nên bạn theo được khóa học mà không chép được code.

Có sẵn một chỗ rất tốt để học drift: số chuyến tháng 4/2020 giảm khoảng 92% so với tháng 1.

## Hiện có

| File | Việc |
|---|---|
| `src/demand/data.py` | Tải dữ liệu, gộp theo giờ, tạo feature, chia theo thời gian |
| `src/demand/train.py` | Train và so với baseline "giờ này tuần trước" |
| `src/demand/api.py` | `/health` và `/predict` |

Train trên tháng 1 và 2/2020 cho MAE 3,52, baseline là 4,19 (7 ngày cuối làm tập test).

```bash
uv run python -m demand.train --months 2020-01 2020-02
```

## Chưa có

Metrics, log, Docker, deploy, registry, kiểm tra dữ liệu, pipeline, giám sát. Đó là việc của ngày 1 đến 7.
