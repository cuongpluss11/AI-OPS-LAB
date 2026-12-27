# Ngày 5: Pipeline và gate cho model

Phần 2: MLOps · Tick tiến độ ở [issue #5](https://github.com/cuongpluss11/AI-OPS-LAB/issues/5)

**Mục tiêu:** Một lệnh chạy hết pipeline, model kém không lọt qua.

## Đọc và làm theo thứ tự

| | File | Nội dung |
|---|---|---|
| 1 | [Lý thuyết](1-theory.md) | Hiểu bản chất, tính tay ví dụ, tự kiểm tra |
| 2 | [Thực hành](2-practice.md) | Từng bước: yêu cầu giao cho AI, cách kiểm tra, điều phải giải thích được |

## Phần lõi

- Viết flow Prefect: tải, kiểm tra, train, đánh giá, đăng ký.
- Thêm retry cho bước tải và đặt lịch chạy.
- Thêm gate: chỉ đổi `champion` khi MAE giảm trên cùng tập test.

## Phá, đo, giải thích

- **Phá:** Ngắt mạng giữa bước tải. Sau đó train với nhãn bị xáo trộn, gate phải chặn.
- **Đo**, ghi vào `docs/metrics.md`: Thời gian chạy từng bước, số lần retry.
- **Giải thích** trong `notes/day-05.md`: Chạy lại một bước hai lần có làm sai kết quả không?

## Phần mở rộng

- Viết job batch dự đoán 24 giờ tới, dùng chung code tạo feature với API.
- Viết ADR chọn orchestrator.

## Tra cứu thêm

- [MLOps Zoomcamp 3: Orchestration](https://github.com/DataTalksClub/mlops-zoomcamp/tree/main/03-orchestration)
- [Prefect docs](https://docs.prefect.io/)

---

[← Ngày 4](../day-04/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 6 →](../day-06/README.md)
