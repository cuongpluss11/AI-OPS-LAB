# Runbook: ML Platform API

## 1. Thông tin service
- Owner: ...
- Repo: ...
- Môi trường: staging / production
- URL: ...
- Dashboard: ...
- Logs: ...
- Alert channel: ...

## 2. Kiến trúc tóm tắt
Client → FastAPI → Model artifact (S3/GCS) → Postgres (predictions)
                      ↓
                 Prometheus → Grafana → Alertmanager

## 3. SLO
| SLI | Mục tiêu | Cửa sổ |
|---|---|---|
| Availability | 99.5% | 30 ngày |
| p95 latency | < 300ms | 5 phút |
| Error rate | < 1% | 5 phút |
| Drift alert | < 24h | 1 ngày |

## 4. Alert và cách xử lý

### 4.1. HighErrorRate
- **Triệu chứng:** 5xx > 1% trong 5 phút.
- **Kiểm tra:** dashboard error rate, log `request_id`, deploy gần nhất.
- **Xử lý nhanh:** rollback image về tag trước.
- **Xử lý gốc:** xem postmortem, thêm test.

### 4.2. HighLatency
- **Kiểm tra:** CPU/memory, model load, DB connection pool, batch size.
- **Xử lý:** scale replica, giảm batch, cache.

### 4.3. DataDrift
- **Kiểm tra:** Evidently report, feature distribution.
- **Xử lý:** trigger retrain, đánh giá model mới, canary.

### 4.4. ModelNotLoaded
- **Kiểm tra:** artifact path, quyền đọc storage, version registry.
- **Xử lý:** rollback version, kiểm tra secret.

## 5. Deploy
```bash
make test
make build
make push TAG=v1.2.3
make deploy TAG=v1.2.3
make smoke
```

## 6. Rollback
```bash
make rollback TAG=v1.2.2
make smoke
```

## 7. Kiểm tra sức khỏe
- `GET /health` → 200
- `GET /metrics` → có `http_requests_total`
- Chạy 5 prediction mẫu, so sánh với expected.

## 8. Liên hệ
- Primary: ...
- Secondary: ...
- Escalation: ...
