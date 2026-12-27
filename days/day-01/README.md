# Ngày 1: API, log, metric

Phần 1: Nền tảng Ops · Tick tiến độ ở [issue #1](https://github.com/cuongpluss11/AI-OPS-LAB/issues/1)

**Mục tiêu:** Hiểu Ops là gì, API hoạt động ra sao, và làm sao biết nó còn tốt.

## Lý thuyết

1. [Ops là gì?](0-ops.md) DevOps, MLOps, LLMOps và các từ cơ bản.
2. [REST API](1-rest.md) URL, method, mã trạng thái. Quen rồi thì bỏ qua.
3. [API, log, metric](2-theory.md) Baseline, middleware, p95.

## Trắc nghiệm và thực hành trên web

Làm thẳng trên trình duyệt, không cần cài gì. Phần này cần đăng nhập.

| Bài | Nội dung | Đọc | Làm |
|---|---|---|---|
| DevOps và CI/CD | Ops là gì, vòng đời từ code tới vận hành | [Bài đọc](https://devopsforpeach.dev/learn/devops-cicd/devops-overview/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#devops-cicd-devops-overview) |
| Nền tảng observability | Golden signals, label và cardinality | [Bài đọc](https://devopsforpeach.dev/learn/observability/foundations/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#observability-foundations) |
| Prometheus và Grafana | Counter, histogram, PromQL | [Bài đọc](https://devopsforpeach.dev/learn/observability/prometheus-grafana/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#observability-prometheus-grafana) |
| Linux cơ bản | File, thư mục, quyền. Quen rồi thì bỏ qua | [Bài đọc](https://devopsforpeach.dev/learn/linux/linux-basics/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#linux-linux-basics) |

**Sửa máy hỏng:** mỗi bài là một máy Linux chạy ngay trong trình duyệt.

- [port-squatter](https://devopsforpeach.dev/challenges/port-squatter/): Một tiến trình chiếm cổng 8080, tắt rồi lại hiện.
- [leaky-env](https://devopsforpeach.dev/challenges/leaky-env/): Đưa mật khẩu viết cứng ra file cấu hình.

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- Trả lời được bằng lời của mình: *MLOps và LLMOps khác nhau ở đâu? Viết 5 câu*

## Làm trên repo, không bắt buộc

Phần này chạy trên máy bạn. Để dành tới khi project cần. Cách làm từng bước: [thực hành](3-practice.md).

Muốn hiểu sâu REST, FastAPI và design pattern thì làm thêm [dự án nhỏ Mini ByteMe](4-mini-project.md).

<details>
<summary>Danh sách việc</summary>

**Phần lõi**

- Chạy `make setup`, `make check`, `make train`, `make serve` ([Bước 1](3-practice.md#bước-1-cài-máy-và-chạy-repo)). Đọc hết code trong `labs/ml-platform` ([Bước 2](3-practice.md#bước-2-đọc-code)).
- Thêm `/metrics` cho Prometheus: số request, số lỗi, độ trễ ([Bước 3](3-practice.md#bước-3-thêm-metric-và-log-json)).
- Log dạng JSON, mỗi request có `request_id` ([Bước 3](3-practice.md#bước-3-thêm-metric-và-log-json), test ở [Bước 4](3-practice.md#bước-4-viết-test)).

**Phá và đo**

- **Đo**, ghi vào `docs/metrics.md`: MAE của model và baseline, p50 và p95 của `/predict` ([Bước 5](3-practice.md#bước-5-đo-p50-và-p95)).
- **Phá:** Xóa `artifacts/model.joblib` rồi chạy lại API. Vì sao dừng ngay lúc khởi động tốt hơn là chạy rồi trả lỗi 500? ([Bước 6](3-practice.md#bước-6-phá-xóa-model))
- Mở PR, CI xanh rồi merge ([Bước 9](3-practice.md#bước-9-mở-pr)).

**Mở rộng**

- Đọc cấu hình từ biến môi trường bằng `pydantic-settings`, thêm `.env.example` ([Bước 7](3-practice.md#bước-7-cấu-hình-bằng-biến-môi-trường)).
- Chuẩn bị cho các ngày sau: tài khoản cloud, API key của một LLM provider, budget alert cho cả hai. Gửi yêu cầu mở quyền AIOps Peach ([Bước 10](3-practice.md#bước-10-chuẩn-bị-cho-các-ngày-sau)).
- Chấm `docs/baseline.md`, điền `docs/learning-contract.md` ([Bước 10](3-practice.md#bước-10-chuẩn-bị-cho-các-ngày-sau)).

</details>

## Tra cứu thêm

- [FastAPI: Middleware](https://fastapi.tiangolo.com/tutorial/middleware/)

---

[Roadmap](../../ROADMAP.md) · [Ngày 2 →](../day-02/README.md)
