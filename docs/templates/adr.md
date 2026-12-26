# ADR-0001: Chọn Prefect làm orchestrator

- **Ngày:** 2026-12-01
- **Trạng thái:** Proposed / Accepted / Superseded
- **Người quyết định:** ...

## Bối cảnh
Pipeline hiện tại chạy bằng cron + script Python. Cần retry, dependency, observability,
và chạy lại một phần pipeline khi lỗi. Team chỉ có 1 người, quen Python.

## Các lựa chọn
1. Cron + Makefile
2. Prefect
3. Airflow
4. Dagster

## Quyết định
Chọn Prefect.

## Lý do
- Python-first, ít boilerplate.
- Retry/caching/schedule có sẵn.
- Chạy local và cloud đều được.
- Đủ để học concepts; sau này chuyển Airflow không khó.

## Hệ quả
- Tích cực: pipeline rõ ràng, retry tự động, dễ demo.
- Tiêu cực: thêm dependency; cần học UI/CLI.
- Rủi ro: Prefect Cloud free tier giới hạn; phải có fallback local.

## Điều kiện xem lại
Nếu công ty dùng Airflow/Kubeflow, hoặc pipeline cần chạy trên K8s với >100 task.
