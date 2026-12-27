# Ngày 1: API, log, metric

Phần 1: Nền tảng Ops

**Mục tiêu:** Repo chạy trên máy bạn, API quan sát được và có số đo tải.

## Học (tối đa 1 giờ)

Chưa quen REST API thì đọc [REST API](day-01-rest.md) trước. Sau đó đọc [lý thuyết cốt lõi](day-01-theory.md), các nguồn còn lại để tra cứu.

- [FastAPI: Middleware](https://fastapi.tiangolo.com/tutorial/middleware/)
- [DevOps Peach: Observability foundations](https://devopsforpeach.dev/#observability-foundations)
- [DevOps Peach: Linux basics](https://devopsforpeach.dev/#linux-linux-basics)

## Thực hành: phần lõi

- [ ] Chạy `make setup`, `make check`, `make train`, `make serve`. Đọc hết code trong `labs/ml-platform`.
- [ ] Thêm `/metrics` cho Prometheus: số request, số lỗi, độ trễ.
- [ ] Log dạng JSON, mỗi request có `request_id`.

## Thực hành: phần mở rộng

- [ ] Đọc cấu hình từ biến môi trường bằng `pydantic-settings`, thêm `.env.example`.
- [ ] Load test bằng k6 hoặc Locust.
- [ ] Chuẩn bị cho các ngày sau: tài khoản cloud, API key của một LLM provider, budget alert cho cả hai. Gửi yêu cầu mở quyền AIOps Peach.
- [ ] Chấm `docs/baseline.md`, điền `docs/learning-contract.md`.

## Phá, đo, giải thích

- [ ] **Phá:** Xóa `artifacts/model.joblib` rồi chạy lại API. Vì sao dừng ngay lúc khởi động tốt hơn là chạy rồi trả lỗi 500?
- [ ] **Đo**, ghi vào `docs/metrics.md`: MAE của model và baseline, p50 và p95 của `/predict`.
- [ ] **Giải thích** trong `notes/day-01.md`: MLOps và LLMOps khác nhau ở đâu? Viết 5 câu.

---

[Roadmap](../ROADMAP.md) · [Ngày 2 →](day-02.md)
