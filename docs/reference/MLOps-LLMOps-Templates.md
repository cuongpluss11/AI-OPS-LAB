# Templates vận hành cho MLOps / LLMOps

Dùng các template này như “định dạng bắt buộc” cho mỗi tuần. Mục đích không phải làm giấy tờ, mà là buộc bạn suy nghĩ như người vận hành: có quyết định, có số đo, có rollback, có bài học.

---

## 0. Learning contract — tuần 0

```markdown
# Learning Contract — 24 tuần MLOps/LLMOps

## Mục tiêu
- ...

## Thời gian
- 10h/tuần; các buổi: ...
- Nghỉ 1 ngày/tuần; không học khi kiệt sức.

## Dự án
1. ML Platform: ...
2. LLM Assistant: ...
3. Capstone: ...

## Định nghĩa “done”
- [ ] Code chạy từ clean clone.
- [ ] Có test + CI.
- [ ] Có metric + dashboard.
- [ ] Có runbook + rollback.
- [ ] Có eval report hoặc postmortem.
- [ ] Có demo 3 phút.

## Luật chống tutorial hell
- Tối đa 2h/tutorial; sau đó rebuild từ trí nhớ.
- Mỗi tuần 1 artifact: code + số đo + 1 trang giải thích.
- Không học tool mới khi project hiện tại chưa ship.
- Mỗi tháng 1 buổi “blank-page design”.

## Review
- Mentor/peer: ...
- Lịch review: ...
- Kênh chia sẻ: ...
```

---

## 1. ADR — Architecture Decision Record

**Đường dẫn gợi ý:** `docs/adr/0001-chon-orchestrator.md`

```markdown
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
```

---

## 2. Runbook — vận hành service

**Đường dẫn gợi ý:** `docs/runbooks/ml-platform.md`

```markdown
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
```

---

## 3. Postmortem — không đổ lỗi

**Đường dẫn gợi ý:** `docs/postmortems/2026-12-01-drift.md`

```markdown
# Postmortem: Drift không được phát hiện trong 3 ngày

- **Ngày sự cố:** ...
- **Thời gian phát hiện:** ...
- **Thời gian khắc phục:** ...
- **Mức độ:** SEV-2
- **Người viết:** ...

## Tóm tắt
Model churn dự đoán sai nhiều hơn bình thường do thay đổi chính sách giá.
Alert drift không bắn vì ngưỡng đặt quá cao và chỉ chạy 1 lần/ngày.

## Ảnh hưởng
- 12% prediction bị sai trong 3 ngày.
- Không có user bị ảnh hưởng trực tiếp (batch job).
- Không mất dữ liệu.

## Dòng thời gian
- 01/12 08:00 — deploy model v1.4.
- 02/12 10:00 — data distribution thay đổi.
- 05/12 09:00 — alert bắn.
- 05/12 09:30 — xác nhận drift.
- 05/12 11:00 — retrain + canary.
- 05/12 14:00 — promote v1.5.

## Root cause
1. Ngưỡng drift dùng PSI > 0.3, trong khi dữ liệu thực tế thay đổi âm thầm (PSI 0.18).
2. Job drift chạy 1 lần/ngày, không theo giờ.
3. Không có alert trên prediction distribution.

## Điều gì tốt
- Rollback nhanh.
- Có runbook.
- Eval gate chặn model kém.

## Điều gì chưa tốt
- Ngưỡng drift không được review định kỳ.
- Thiếu monitor trên input schema.
- Chưa có chủ sở hữu cho alert drift.

## Hành động
| Hành động | Owner | Deadline | Trạng thái |
|---|---|---|---|
| Hạ ngưỡng PSI xuống 0.15 | ... | 07/12 | Done |
| Chạy drift mỗi 2h | ... | 08/12 | Done |
| Thêm alert prediction distribution | ... | 10/12 | In progress |
| Thêm test schema | ... | 12/12 | Todo |

## Bài học
- Alert phải được test bằng dữ liệu giả lập.
- Ngưỡng là quyết định sản phẩm, không phải hằng số.
```

---

## 4. Eval report — LLM/RAG

**Đường dẫn gợi ý:** `docs/evals/2026-12-01-rag-v1.md`

```markdown
# Eval Report: Internal Knowledge Assistant v1

- **Ngày:** ...
- **Commit:** ...
- **Prompt version:** v1.3
- **Model:** ...
- **Dataset:** 100 câu hỏi, 3 domain, có reference answer + contexts.

## 1. Kết quả tổng quan
| Metric | Baseline | v1.3 | Ngưỡng | Đạt? |
|---|---|---|---|---|
| Hit rate @5 | 0.72 | 0.86 | ≥ 0.85 | ✅ |
| MRR | 0.61 | 0.74 | ≥ 0.70 | ✅ |
| Faithfulness | 0.78 | 0.88 | ≥ 0.85 | ✅ |
| Answer relevancy | 0.81 | 0.87 | ≥ 0.85 | ✅ |
| Context precision | 0.65 | 0.79 | ≥ 0.75 | ✅ |
| Context recall | 0.70 | 0.84 | ≥ 0.80 | ✅ |
| p95 latency | 2.1s | 1.4s | ≤ 1.5s | ✅ |
| Cost/request | $0.012 | $0.009 | ≤ $0.01 | ✅ |

## 2. Phân tích lỗi
| Nhóm lỗi | Số lượng | Ví dụ | Nguyên nhân |
|---|---|---|---|
| Retrieval miss | 8 | Câu hỏi về chính sách hoàn tiền | Chunk quá lớn |
| Không có citation | 3 | ... | Prompt thiếu instruction |
| Trả lời quá dài | 2 | ... | Không giới hạn token |
| Hallucination | 1 | ... | Context rỗng |

## 3. Thay đổi so với baseline
- Thêm hybrid search (BM25 + vector).
- Thêm reranker.
- Giảm chunk size từ 1000 → 600 token.
- Thêm instruction “chỉ trả lời dựa trên context, nếu không có thì nói không biết”.

## 4. Regression tests mới
- 8 câu retrieval miss → thêm vào golden set.
- 1 hallucination → thêm test case.

## 5. Quyết định
- **Release:** Có, nếu CI eval gate pass và canary 10% không giảm feedback.
- **Rollback:** Prompt v1.2 nếu faithfulness < 0.85 trong 24h.
- **Việc tiếp theo:** cải thiện chunking cho tài liệu pháp lý; thêm semantic cache.

## 6. Chi phí
- Eval 100 câu: $0.40.
- Chạy CI mỗi PR: ~$0.10.
- Budget tháng: $50; alert ở 80%.
```

---

## 5. Production Readiness Review (PRR)

**Đường dẫn gợi ý:** `docs/prr/support-copilot.md`

```markdown
# PRR: Support Copilot

## A. Service
- [ ] Có owner rõ ràng.
- [ ] Có SLO + error budget.
- [ ] Có dashboard + alert.
- [ ] Có runbook.
- [ ] Có rollback đã test.
- [ ] Có capacity plan (load test).
- [ ] Có cost model + budget alert.

## B. Data & model
- [ ] Data versioned (DVC/lakeFS).
- [ ] Schema validation.
- [ ] Model registry + model card.
- [ ] Training reproducible.
- [ ] Eval dataset + baseline.
- [ ] Bias/fairness check (nếu applicable).
- [ ] Drift monitoring.

## C. LLM app
- [ ] Prompt versioned.
- [ ] Golden set + eval metrics.
- [ ] Eval gate trong CI.
- [ ] Tracing (OTel/Langfuse).
- [ ] Token/cost per request.
- [ ] Fallback provider/model.
- [ ] Rate limit + timeout + retry.
- [ ] Guardrails input/output.
- [ ] Prompt injection tests.
- [ ] PII redaction.
- [ ] Human-in-the-loop cho action rủi ro.

## D. Security
- [ ] Threat model (OWASP LLM Top 10).
- [ ] Least privilege cho tool/agent.
- [ ] Secrets trong secret manager.
- [ ] Không log PII/secrets.
- [ ] Dependency scan.
- [ ] Container scan.
- [ ] Multi-tenant isolation (nếu có).

## E. Operations
- [ ] On-call rotation hoặc escalation.
- [ ] Incident severity definition.
- [ ] Postmortem template.
- [ ] Game day đã chạy.
- [ ] Backup/restore (nếu có state).
- [ ] Provider outage drill.
- [ ] Cost spike drill.

## F. Documentation
- [ ] README chạy được từ clean clone.
- [ ] Architecture diagram.
- [ ] ADR cho quyết định lớn.
- [ ] Eval report.
- [ ] Runbook.
- [ ] Postmortem gần nhất.
- [ ] 90-day roadmap.

## Kết luận
- [ ] Ready for production
- [ ] Ready for limited beta
- [ ] Not ready — lý do: ...
```

---

## 6. Model card

```markdown
# Model Card: Churn Predictor v1.4

## Mục đích
Dự đoán khách hàng có khả năng rời bỏ trong 30 ngày.

## Dữ liệu
- Nguồn: ...
- Khoảng thời gian: ...
- Số dòng: ...
- Feature: ...
- Loại trừ: PII, leakage.

## Model
- Loại: LightGBM
- Hyperparameter: ...
- Training date: ...
- Artifact: ...

## Metrics
| Metric | Validation | Test |
|---|---|---|
| AUC | 0.84 | 0.82 |
| Precision@10% | 0.61 | 0.59 |
| Recall@10% | 0.48 | 0.46 |

## Hạn chế
- Không dùng cho khách hàng < 30 ngày.
- Có thể bias với nhóm tuổi > 60.
- Cần review hàng quý.

## Cách dùng
- Batch scoring hàng ngày.
- Không dùng cho quyết định tự động từ chối dịch vụ.

## Monitoring
- Drift: PSI < 0.15.
- Performance: AUC rolling 30 ngày.
- Alert: Slack #ml-alerts.
```

---

## 7. LLM threat model

```markdown
# Threat Model: Internal Knowledge Assistant

## 1. Tài sản
- Tài liệu nội bộ.
- PII của khách hàng.
- API key provider.
- Quyền truy cập tool (lookup order, create ticket).

## 2. Luồng dữ liệu
User → API → Retriever → LLM → Guardrails → User
                     ↓
                 Tool calls → Internal systems

## 3. Mối đe dọa (OWASP LLM Top 10)
| ID | Mối đe dọa | Kịch bản | Giảm thiểu |
|---|---|---|---|
| LLM01 | Prompt injection | Tài liệu chứa “ignore previous instructions” | Tách context, delimiters, guardrail, human review |
| LLM02 | Sensitive info disclosure | Prompt chứa PII | Redaction, data minimization |
| LLM04 | Data/model poisoning | Tài liệu độc hại trong KB | Source allowlist, review, checksum |
| LLM05 | Improper output handling | Output chứa HTML/JS | Escape, schema validation |
| LLM06 | Excessive agency | Agent có quyền xóa ticket | Least privilege, HITL, sandbox |
| LLM07 | System prompt leakage | User hỏi system prompt | Không chứa secret trong prompt, refusal |
| LLM08 | Vector/embedding weakness | Truy cập chéo tenant | Namespace, access control |
| LLM10 | Unbounded consumption | Loop vô hạn, token spike | Max token, rate limit, budget |

## 4. Red-team tests
- [ ] Direct injection
- [ ] Indirect injection qua tài liệu
- [ ] PII extraction
- [ ] Tool abuse
- [ ] Cost spike
- [ ] Cross-tenant retrieval

## 5. Kết quả
- ...
```

---

## 8. Cost model

```markdown
# Cost Model: Support Copilot

## 1. Đơn vị
- 1 ticket = 1 request.
- 1 ngày = 2,000 ticket.
- 1 tháng = 60,000 ticket.

## 2. Chi phí
| Thành phần | Đơn giá | Số lượng/tháng | Chi phí |
|---|---|---|---|
| LLM input token | $x/1M | ... | ... |
| LLM output token | $y/1M | ... | ... |
| Embedding | $z/1M | ... | ... |
| Vector DB | $... | ... | ... |
| GPU (nếu self-host) | $.../h | ... | ... |
| Observability | $... | ... | ... |
| **Tổng** |  |  | **$...** |

## 3. Cost per ticket
- Trung bình: $...
- P95: $...
- Budget: $.../tháng; alert 80%.

## 4. Tối ưu
- Cache semantic: giảm 20–30% request.
- Route model nhỏ cho câu dễ: giảm 40% cost.
- Rerank chỉ top 20: giảm token.
- Batch embedding: giảm 50% thời gian.

## 5. Tradeoff
- Model rẻ hơn: faithfulness giảm 3%.
- Cache: có thể trả lời cũ; TTL 1h.
```

---

## 9. Weekly review

```markdown
# Weekly Review — Tuần ...

## 1. Mục tiêu tuần
- ...

## 2. Đã ship
- [ ] Code:
- [ ] Test:
- [ ] Docs:
- [ ] Demo:

## 3. Số đo
| Metric | Đầu tuần | Cuối tuần | Ghi chú |
|---|---|---|---|
| ... | ... | ... | ... |

## 4. Đã phá gì / sửa gì
- ...

## 5. Học được gì
- ...

## 6. Chưa làm được / blocker
- ...

## 7. Tuần sau
- [ ] ...
- [ ] ...
- [ ] ...

## 8. Tự chấm rubric
| Chiều | Điểm | Ghi chú |
|---|---|---|
| Reproducibility | ... | ... |
| Testing | ... | ... |
| CI/CD | ... | ... |
| Observability | ... | ... |
| Reliability | ... | ... |
| Security | ... | ... |
| Cost | ... | ... |
| Documentation | ... | ... |
```

---

## 10. Cách dùng templates

- **Mỗi tuần:** 1 weekly review + 1 ADR hoặc eval report/runbook.
- **Mỗi phase:** 1 PRR + 1 postmortem.
- **Mỗi sự cố:** 1 postmortem, không đổ lỗi.
- **Mỗi thay đổi lớn:** 1 ADR.
- **Mỗi lần release LLM:** 1 eval report + cập nhật runbook.

> Nếu bạn chỉ làm được 1 template, hãy làm **runbook**. Nó là thứ chứng minh bạn có thể vận hành, không chỉ build.
