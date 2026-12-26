# Ngày 5: Pipeline và gate cho model

Phần 2: MLOps

**Mục tiêu:** Một lệnh chạy hết pipeline, model kém không lọt qua.

## Học (tối đa 1 giờ)

Đọc nguồn đầu tiên, các nguồn còn lại để tra cứu.

- [MLOps Zoomcamp 3: Orchestration](https://github.com/DataTalksClub/mlops-zoomcamp/tree/main/03-orchestration)
- [Prefect docs](https://docs.prefect.io/)

## Thực hành: phần lõi

- [ ] Viết flow Prefect: tải, kiểm tra, train, đánh giá, đăng ký.
- [ ] Thêm retry cho bước tải và đặt lịch chạy.
- [ ] Thêm gate: chỉ đổi `champion` khi MAE giảm trên cùng tập test.

## Thực hành: phần mở rộng

- [ ] Viết job batch dự đoán 24 giờ tới, dùng chung code tạo feature với API.
- [ ] Viết ADR chọn orchestrator.

## Phá, đo, giải thích

- [ ] **Phá:** Ngắt mạng giữa bước tải. Sau đó train với nhãn bị xáo trộn, gate phải chặn.
- [ ] **Đo**, ghi vào `docs/metrics.md`: Thời gian chạy từng bước, số lần retry.
- [ ] **Giải thích** trong `notes/day-05.md`: Chạy lại một bước hai lần có làm sai kết quả không?

---

[← Ngày 4](day-04.md) · [Roadmap](../ROADMAP.md) · [Ngày 6 →](day-06.md)
