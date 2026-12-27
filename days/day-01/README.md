# Ngày 1: API, log, metric

Phần 1: Nền tảng Ops · Tick tiến độ ở [issue #1](https://github.com/cuongpluss11/AI-OPS-LAB/issues/1)

**Mục tiêu:** Repo chạy trên máy bạn, API quan sát được và có số đo tải.

## Đọc và làm theo thứ tự

| | File | Nội dung | Thời gian ước lượng |
|---|---|---|---|
| 0 | [Ops là gì?](0-ops.md) | DevOps, MLOps, LLMOps và các từ cơ bản. Đọc đầu tiên | 45 phút |
| 1 | [REST API](1-rest.md) | URL, method, mã trạng thái, bài tập `curl`. Quen rồi thì bỏ qua | 1 giờ |
| 2 | [Lý thuyết cốt lõi](2-theory.md) | Baseline, middleware, log, metric, p95 | 1 giờ |
| 3 | [Thực hành](3-practice.md) | Cách làm từng bước, có code đầy đủ | 4 đến 5 giờ |
| 4 | [Dự án nhỏ: Mini ByteMe](4-mini-project.md) | REST viết tay, FastAPI và design pattern. Không bắt buộc để sang Ngày 2 | 8 giờ |

Tra cứu thêm: [FastAPI: Middleware](https://fastapi.tiangolo.com/tutorial/middleware/), [DevOps Peach: Observability foundations](https://devopsforpeach.dev/#observability-foundations), [DevOps Peach: Linux basics](https://devopsforpeach.dev/#linux-linux-basics).

## Phần lõi

- Chạy `make setup`, `make check`, `make train`, `make serve` ([Bước 1](3-practice.md#bước-1-cài-máy-và-chạy-repo)). Đọc hết code trong `labs/ml-platform` ([Bước 2](3-practice.md#bước-2-đọc-code)).
- Thêm `/metrics` cho Prometheus: số request, số lỗi, độ trễ ([Bước 3](3-practice.md#bước-3-thêm-metric-và-log-json)).
- Log dạng JSON, mỗi request có `request_id` ([Bước 3](3-practice.md#bước-3-thêm-metric-và-log-json), test ở [Bước 4](3-practice.md#bước-4-viết-test)).

## Phá, đo, giải thích

- **Đo**, ghi vào `docs/metrics.md`: MAE của model và baseline, p50 và p95 của `/predict` ([Bước 5](3-practice.md#bước-5-đo-p50-và-p95)).
- **Phá:** Xóa `artifacts/model.joblib` rồi chạy lại API. Vì sao dừng ngay lúc khởi động tốt hơn là chạy rồi trả lỗi 500? ([Bước 6](3-practice.md#bước-6-phá-xóa-model))
- **Giải thích** trong `notes/day-01.md`: MLOps và LLMOps khác nhau ở đâu? Viết 5 câu ([Bước 8](3-practice.md#bước-8-ghi-số-đo-và-ghi-chú)).
- Mở PR, CI xanh rồi merge ([Bước 9](3-practice.md#bước-9-mở-pr)).

## Phần mở rộng

- Đọc cấu hình từ biến môi trường bằng `pydantic-settings`, thêm `.env.example` ([Bước 7](3-practice.md#bước-7-cấu-hình-bằng-biến-môi-trường)).
- Chuẩn bị cho các ngày sau: tài khoản cloud, API key của một LLM provider, budget alert cho cả hai. Gửi yêu cầu mở quyền AIOps Peach ([Bước 10](3-practice.md#bước-10-chuẩn-bị-cho-các-ngày-sau)).
- Chấm `docs/baseline.md`, điền `docs/learning-contract.md` ([Bước 10](3-practice.md#bước-10-chuẩn-bị-cho-các-ngày-sau)).

---

[Roadmap](../../ROADMAP.md) · [Ngày 2 →](../day-02/README.md)
