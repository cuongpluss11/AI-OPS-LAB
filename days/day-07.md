# Ngày 7: Giám sát, drift, train lại

Phần 2: MLOps

**Mục tiêu:** Biết model tệ đi trước khi người dùng báo.

## Học (tối đa 1 giờ)

Đọc nguồn đầu tiên, các nguồn còn lại để tra cứu.

- [MLOps Zoomcamp 5: Monitoring](https://github.com/DataTalksClub/mlops-zoomcamp/tree/main/05-monitoring)
- [DevOps Peach: Alerting và SLO](https://devopsforpeach.dev/#observability-alerting-slo)
- [Evidently docs](https://docs.evidentlyai.com/)

## Thực hành: phần lõi

- [ ] Dashboard Grafana: độ trễ, traffic, lỗi, mức bão hòa.
- [ ] So sánh feature của tháng mới với tập train bằng Evidently.
- [ ] Alert khi drift, và alert kích hoạt flow train lại.

## Thực hành: phần mở rộng

- [ ] Tính MAE thật khi số chuyến thực tế về, trễ 24 giờ.
- [ ] Mỗi alert trỏ tới một mục trong runbook.
- [ ] Chấm `docs/rubric.md`.

## Phá, đo, giải thích

- [ ] **Phá:** Dùng dữ liệu tháng 4/2020. Số chuyến giảm khoảng 92% vì Covid, đây là drift thật.
- [ ] **Đo**, ghi vào `docs/metrics.md`: Thời gian từ lúc drift tới lúc alert, điểm rubric.
- [ ] **Giải thích** trong `notes/day-07.md`: Chưa có nhãn thật thì giám sát chất lượng model bằng gì?

## Gate của phần này

- [ ] Dùng dữ liệu tháng 4/2020 thì alert bắn, model được train lại, model kém bị chặn. Rubric từ 8/16.

---

[← Ngày 6](day-06.md) · [Roadmap](../ROADMAP.md) · [Ngày 8 →](day-08.md)
