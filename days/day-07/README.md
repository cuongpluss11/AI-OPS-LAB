# Ngày 7: Giám sát, drift, train lại

Phần 2: MLOps · Tick tiến độ ở [issue #7](https://github.com/cuongpluss11/AI-OPS-LAB/issues/7)

**Mục tiêu:** Biết model tệ đi trước khi người dùng báo.

## Đọc và làm theo thứ tự

| | File | Nội dung |
|---|---|---|
| 1 | [Lý thuyết](1-theory.md) | Hiểu bản chất, tính tay ví dụ, tự kiểm tra |
| 2 | [Thực hành](2-practice.md) | Từng bước: yêu cầu giao cho AI, cách kiểm tra, điều phải giải thích được |

## Phần lõi

- Dashboard Grafana: độ trễ, traffic, lỗi, mức bão hòa.
- So sánh feature của tháng mới với tập train bằng Evidently.
- Alert khi drift, và alert kích hoạt flow train lại.

## Phá, đo, giải thích

- **Phá:** Dùng dữ liệu tháng 4/2020. Số chuyến giảm khoảng 92% vì Covid, đây là drift thật.
- **Đo**, ghi vào `docs/metrics.md`: Thời gian từ lúc drift tới lúc alert, điểm rubric.
- **Giải thích** trong `notes/day-07.md`: Chưa có nhãn thật thì giám sát chất lượng model bằng gì?

## Phần mở rộng

- Tính MAE thật khi số chuyến thực tế về, trễ 24 giờ.
- Mỗi alert trỏ tới một mục trong runbook.
- Chấm `docs/rubric.md`.

## Gate của phần này

- Dùng dữ liệu tháng 4/2020 thì alert bắn, model được train lại, model kém bị chặn. Rubric từ 8/16.

## Tra cứu thêm

- [MLOps Zoomcamp 5: Monitoring](https://github.com/DataTalksClub/mlops-zoomcamp/tree/main/05-monitoring)
- [DevOps Peach: Alerting và SLO](https://devopsforpeach.dev/#observability-alerting-slo)
- [Evidently docs](https://docs.evidentlyai.com/)

---

[← Ngày 6](../day-06/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 8 →](../day-08/README.md)
