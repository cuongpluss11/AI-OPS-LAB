# Lộ trình MLOps → LLMOps 2026
## Từ nền tảng ML/LLM đến vận hành production trong 24 tuần

**Dành cho:** người đã biết ML cơ bản, biết LLM foundation (token, embedding, prompt, RAG ở mức khái niệm), nhưng chưa có nền Ops.

**Thời lượng mặc định:** 24 tuần × 10 giờ/tuần ≈ 240 giờ. Có bản 12 tuần (sprint) và 36 tuần (deep) ở cuối tài liệu.

**Sản phẩm đầu ra:**
1. Một hệ thống ML end-to-end có tracking, pipeline, registry, deployment, monitoring, retraining.
2. Một hệ thống LLM end-to-end có RAG, eval, tracing, cost/latency, guardrails.
3. Một capstone tích hợp cả hai, kèm bộ tài liệu vận hành: ADR, runbook, postmortem, eval report, production readiness review.
4. Portfolio đủ để nói chuyện với nhà tuyển dụng bằng artifact, không phải bằng chứng chỉ.

**Nguyên tắc xuyên suốt:** học bằng cách **xây – đo – phá – sửa – giải thích**, không phải xem hết tutorial.

---

## 0. TL;DR — 5 điều cần nhớ

1. **MLOps là nền, LLMOps là lớp mở rộng.** Đừng nhảy thẳng vào LLMOps khi chưa biết Docker, CI/CD, logging, monitoring. Ngược lại, đừng học MLOps mãi mà không chạm LLM: năm 2026, hầu hết hệ thống AI đều có một lớp LLM.
2. **Một hệ thống xuyên suốt quan trọng hơn 50 tutorial rời rạc.** Chọn một domain, một repo, một stack tối giản; mỗi tuần làm nó “production hơn” một chút.
3. **Mỗi tuần phải có 3 thứ:** code chạy được, một con số đo được, một trang giải thích được. Không có 3 thứ này thì coi như chưa học xong.
4. **Eval-first cho LLM, reproducibility-first cho ML, reliability-first cho cả hai.** Đây là 3 trục phân biệt người “biết tool” và người “vận hành được”.
5. **Tool thay đổi nhanh; 5 năng lực bền vững là:** reproducibility, automation, observability, reliability, security/cost. Học tool để luyện 5 năng lực này, không phải để sưu tầm tool.

---

## 1. Bối cảnh 2026: MLOps và LLMOps đang ở đâu

### 1.1. Định nghĩa ngắn gọn

- **MLOps** là tập thực hành để đưa model ML (thường do team tự train) vào production và giữ nó hoạt động: version data/code/model, tự động hóa pipeline, deploy, monitor drift, retrain, governance.
- **LLMOps** là tập thực hành để vận hành **hệ thống ứng dụng** xây trên foundation model: quản lý prompt, retrieval/RAG, eval chất lượng câu trả lời, tracing, cost/latency, guardrails, agent/tool permissions, thay đổi model/provider.

LLMOps **không thay thế** MLOps. Nó thêm một lớp operation lên trên:

| Khía cạnh | MLOps | LLMOps |
|---|---|---|
| Đối tượng chính | Model tự train | Foundation model + application layer |
| Artifact quan trọng | Data, features, weights, pipeline | Prompt, retrieval index, eval set, traces |
| Thay đổi điển hình | Retrain, đổi feature | Đổi prompt, chunking, model, retrieval |
| Đo chất lượng | Accuracy, F1, AUC, drift | Faithfulness, relevance, groundedness, LLM-as-judge, human feedback |
| Rủi ro đặc thù | Data leakage, drift, training-serving skew | Hallucination, prompt injection, PII leak, cost spike, provider outage |
| Chi phí lớn nhất | Compute training | Token inference |
| Kỹ năng mới | CI/CD, registry, orchestration | Eval, tracing, gateway, guardrails, cost control |

### 1.2. Điều gì đã thay đổi trong 2025–2026

1. **Eval trở thành trung tâm.** Với LLM, không có “accuracy” đơn giản. Các team nghiêm túc dùng golden set, LLM-as-judge, retrieval metrics, online feedback và eval gate trong CI.
2. **Observability cho LLM đã chuẩn hóa hơn.** OpenTelemetry GenAI semantic conventions (dù vẫn ở trạng thái Development, nên pin version) trở thành vocabulary chung cho span, token, cost, agent/tool calls. Langfuse và Arize Phoenix đặc biệt mạnh về OTel-native; LangSmith cũng có hỗ trợ OTel.
3. **Agent và MCP mang đến bài toán ops mới.** Tool permissions, sandboxing, human-in-the-loop, trajectory evaluation, idempotency, cost per task — không chỉ “prompt hay”.
4. **AI gateway trở thành hạ tầng bắt buộc khi có nhiều provider/model.** Routing, fallback, rate limit, budget, caching, logging tập trung.
5. **Security được đưa lên đầu.** OWASP LLM Top 10 (prompt injection, excessive agency, sensitive information disclosure, vector/embedding weaknesses, unbounded consumption) trở thành checklist thiết kế, không phải phụ lục.
6. **Cost/latency là SLO hạng nhất.** TTFT, p95 latency, token/request, cost/1K request, cache hit rate, GPU utilization — phải có dashboard và alert.
7. **MLOps nền tảng vẫn cần.** Data pipeline, model registry, CI/CD, monitoring, incident response vẫn là xương sống. Ai chỉ biết gọi API LLM sẽ thiếu năng lực vận hành khi hệ thống lớn lên.

### 1.3. Vì sao lộ trình này chọn “một đường xương sống”

Trên thị trường có rất nhiều khóa học. Nếu học song song 5 khóa, bạn sẽ rơi vào tutorial hell. Lộ trình này chọn:

- **MLOps Zoomcamp** (DataTalks.Club, miễn phí) làm xương sống cho MLOps: tracking, orchestration, deployment, monitoring, CI/CD, project cuối khóa.
- **LLM Zoomcamp 2026** (DataTalks.Club, miễn phí) làm xương sống cho LLMOps: agentic RAG, vector search, orchestration, evaluation, monitoring, capstone.
- **AI Engineering** (Chip Huyen) và **Designing Machine Learning Systems** (Chip Huyen) làm bộ khung khái niệm.
- Các khóa khác chỉ dùng để tra cứu hoặc đào sâu một chủ đề, không dùng để “học thay”.

> **Nguyên tắc chọn tài nguyên:** tại một thời điểm, chỉ có **1 khóa chính + 1 sách + tài liệu chính thức**. Mọi thứ khác là optional, chỉ mở khi dự án cần.

---

## 2. Đánh giá đầu vào và mục tiêu đầu ra

### 2.1. Giả định đầu vào

Bạn đã có:

- Python cơ bản: function, class, virtualenv, pip/uv.
- ML cơ bản: train/test split, cross-validation, overfitting, precision/recall/F1, scikit-learn.
- LLM foundation: token, embedding, context window, prompt, RAG ở mức khái niệm, gọi API LLM.
- Chưa có hoặc rất ít: Linux/CLI, Git workflow, Docker, CI/CD, cloud, monitoring, incident response.

Nếu thiếu Python hoặc ML cơ bản, dành 1–2 tuần ôn trước bằng **ML Zoomcamp** hoặc **Hugging Face LLM Course**. Đừng bắt đầu MLOps khi chưa từng train một model và đọc được metric.

### 2.2. Skills audit (tự chấm 0–3)

| Kỹ năng | 0 = chưa biết | 1 = đã đọc | 2 = làm được với hướng dẫn | 3 = tự làm + debug |
|---|---|---|---|---|
| Linux/CLI, process, port, env var |  |  |  |  |
| Git branch/PR/rebase |  |  |  |  |
| Python packaging, test, lint |  |  |  |  |
| Docker image/container/compose |  |  |  |  |
| FastAPI/REST API |  |  |  |  |
| CI/CD (GitHub Actions) |  |  |  |  |
| Cloud IAM/storage/compute |  |  |  |  |
| Terraform/IaC |  |  |  |  |
| MLflow tracking/registry |  |  |  |  |
| Data versioning/validation |  |  |  |  |
| Orchestration (Prefect/Airflow) |  |  |  |  |
| Deployment patterns, rollback |  |  |  |  |
| Monitoring, drift, alerting |  |  |  |  |
| LLM API, prompt, RAG |  |  |  |  |
| LLM eval (golden set, judge) |  |  |  |  |
| LLM tracing/observability |  |  |  |  |
| LLM security/guardrails |  |  |  |  |
| Cost/latency optimization |  |  |  |  |

**Mục tiêu sau 24 tuần:** đạt mức **2–3** ở phần lớn kỹ năng; mức **3–4** ở 2 lĩnh vực bạn chọn làm chuyên sâu (gợi ý: LLM eval & observability, và deployment/reliability).

### 2.3. “Nắm vững” nghĩa là gì?

Đừng đo bằng “đã xem hết video”. Đo bằng 5 tiêu chí:

1. **Tự build lại** hệ thống tương tự từ đầu, chỉ dùng docs, không copy tutorial.
2. **Debug được** khi có sự cố: đọc log, trace, metric, tìm root cause, fix, viết postmortem.
3. **Giải thích được tradeoff:** vì sao chọn batch vs online, RAG vs fine-tune, canary vs blue-green, provider nào, cost bao nhiêu.
4. **Vận hành được 1 tuần không cần tác giả:** deploy, rollback, xử lý alert, cập nhật prompt/model.
5. **Dạy lại được:** viết bài hoặc present 10 phút mà người khác làm theo được.

### 2.4. Mục tiêu năng lực (competency map)

| Lĩnh vực | Mục tiêu cuối lộ trình | Bằng chứng |
|---|---|---|
| Ops foundations | L3 — vận hành độc lập | Repo clean-clone deploy được, CI xanh, rollback |
| MLOps lifecycle | L3 | Pipeline reproducible, registry, retraining |
| LLMOps lifecycle | L3 | RAG + eval + tracing + cost + guardrails |
| Reliability | L3 | SLO, alert, runbook, game day |
| Security | L2–L3 | Threat model, red-team report, guardrails |
| Cost/performance | L2–L3 | Cost model, load test, tối ưu có đo lường |
| Architecture | L3 | ADR, diagram, tradeoff analysis |
| Communication | L3 | Case study, demo, postmortem, blog |
| Chuyên sâu | L4 ở 1–2 lĩnh vực | Eval/observability hoặc serving/platform |

---

## 3. Nguyên tắc thiết kế: thoát tutorial hell

### 3.1. Tỷ lệ 70/20/10

- **70% thời gian:** build, deploy, debug, đo, viết tài liệu.
- **20%:** đọc code người khác, review, đọc docs, tham gia community.
- **10%:** xem video/đọc sách lý thuyết.

Nếu một tuần bạn xem video quá 30% thời gian, đó là dấu hiệu đang trượt sang tiêu thụ thụ động.

### 3.2. Vòng lặp học tập: Build → Measure → Break → Fix → Explain

1. **Build** một phiên bản nhỏ nhất chạy được.
2. **Measure** bằng ít nhất một metric (latency, accuracy, eval score, cost).
3. **Break** có chủ đích: xóa env var, làm drift data, đổi prompt, tắt provider, tăng tải.
4. **Fix** và ghi lại root cause.
5. **Explain** trong 1 trang: ADR, runbook, eval report hoặc blog.

### 3.3. 10 quy tắc chống tutorial hell

1. **Một repo xuyên suốt.** Không tạo project mới cho mỗi tutorial. Dùng `ai-ops-lab` với các thư mục `projects/`, `labs/`, `docs/`.
2. **Tutorial chỉ là nguyên liệu.** Timebox tối đa 2 giờ/tutorial. Sau đó đóng tab và rebuild từ trí nhớ.
3. **Không copy-paste.** Gõ lại code, đổi dataset/domain, đổi tên biến, thêm một yêu cầu production.
4. **Mỗi tutorial phải “đi xa hơn” một bước.** Thêm test, auth, retry, logging, monitoring, eval gate hoặc rollback.
5. **Phá nó.** Mỗi tuần một “break/fix drill” 30–60 phút. Không phá thì không hiểu.
6. **Viết 1 trang mỗi tuần.** ADR, runbook, eval report, postmortem hoặc weekly review.
7. **Đo bằng số.** Không có số thì không có tiến bộ. Ghi vào `metrics.md`.
8. **Nhờ người review.** Ít nhất 1 PR review/tuần; review lại 2 repo của người khác.
9. **Spaced repetition.** 15 phút/tuần quiz khái niệm; mỗi tháng 1 lần “blank-page design” (vẽ lại kiến trúc từ đầu).
10. **Ship.** Cuối mỗi phase phải có demo public, link repo, README chạy được. Không demo = chưa xong.

### 3.4. Nhịp học hàng tuần (10–11 giờ)

| Buổi | Thời lượng | Việc làm |
|---|---|---|
| Thứ 2 | 1h | Đọc khái niệm + viết mục tiêu tuần + cập nhật backlog |
| Thứ 3–5 | 2h/ngày | Build theo backlog, commit mỗi ngày |
| Thứ 6 | 1h | Đo metric + viết ADR/eval report |
| Thứ 7 | 2h | Break/fix drill + load test + cập nhật runbook |
| Chủ nhật | 1h | Review tuần, spaced repetition, lên kế hoạch tuần sau |

Tổng: 1 + 6 + 1 + 2 + 1 = 11h. Có thể co giãn.

### 3.5. Ba thứ cấm kỵ

- **Không học Kubernetes** trước khi biết Docker, API, CI/CD. K8s chỉ giải quyết bài toán orchestration ở quy mô lớn; học sớm sẽ tốn thời gian và dễ nản.
- **Không học 5 tool cùng lúc.** Mỗi layer chọn 1 default; chỉ đổi khi có lý do rõ ràng.
- **Không đọc hết sách trước khi build.** Sách là bản đồ; dự án là lãnh thổ.

---

## 4. Kiến trúc tham chiếu và stack tối giản

### 4.1. Kiến trúc tổng quát

```
Data sources
   │
   ▼
Ingestion + validation ──► Feature/data versioning
   │
   ▼
Training pipeline (orchestrator)
   │  experiments → registry
   ▼
Model artifact ──► Serving (batch/online)
   │                    │
   │                    ▼
   │              API gateway / load balancer
   │                    │
   ▼                    ▼
Monitoring ◄──── Logs / metrics / traces
   │
   ▼
Alerts → on-call → runbook → postmortem → retrain
```

Với LLM app:

```
User ──► API gateway (auth, rate limit, routing)
           │
           ├──► Retrieval service (pgvector, hybrid search, rerank)
           │        │
           │        ▼
           ├──► LLM provider(s) / vLLM
           │        │
           ▼        ▼
        Guardrails (input/output)
           │
           ▼
        Answer + citations
           │
           ▼
     Tracing / eval / feedback / cost dashboard
```

### 4.2. Stack tham chiếu (chọn 1 default mỗi layer)

| Layer | Default | Alternative | Khái niệm cần học |
|---|---|---|---|
| OS/CLI | Linux/WSL2 + bash | macOS | process, port, permission, env |
| Python | uv + ruff + pytest + pydantic | poetry/conda | packaging, test, config |
| API | FastAPI | Flask | contract, validation, OpenAPI |
| Container | Docker + compose | Podman | isolation, reproducibility |
| CI/CD | GitHub Actions | GitLab CI | automation, gate, artifact |
| Cloud | AWS hoặc GCP free tier | Azure | IAM, storage, compute, cost |
| IaC | Terraform | Pulumi | declarative infra |
| Tracking | MLflow | W&B | experiment, registry |
| Data version | DVC | lakeFS | reproducibility |
| Data validation | Pandera | Great Expectations | schema, quality |
| Orchestration | Prefect | Dagster/Airflow | DAG, retry, schedule |
| Serving | FastAPI + BentoML (optional) | KServe | latency, batching, rollout |
| Monitoring | Prometheus + Grafana + Evidently | Arize/Fiddler | RED/USE, drift |
| LLM tracing | Langfuse (OTel) | Phoenix/LangSmith | span, token, cost |
| Eval | promptfoo + RAGAS + pytest | DeepEval | golden set, judge, gate |
| Gateway | LiteLLM | OpenRouter/Portkey | routing, fallback, budget |
| Vector DB | pgvector | Qdrant/Chroma | retrieval, index |
| Guardrails | Pydantic + LLM Guard/Llama Guard | NeMo Guardrails | injection, PII, output |
| Agent | Python tool loop + LangGraph (optional) | CrewAI/AutoGen | tool, state, HITL |
| LLM serving | vLLM (lab) | TGI/TensorRT-LLM | TTFT, throughput, quantization |
| Fine-tuning | PEFT/LoRA + TRL/Unsloth | managed fine-tuning | data, eval, cost |

> **Quy tắc:** default là để học; alternative là để mở rộng khi đi làm. Đừng học cả hai cùng lúc.

**Chọn tool eval thế nào:**
- **promptfoo**: regression test, so sánh prompt/model, red teaming, CI gate.
- **RAGAS**: đo retrieval + generation của RAG (faithfulness, context precision/recall).
- **DeepEval**: nếu muốn viết eval như pytest và tích hợp CI Python-native.
- **Langfuse/Phoenix**: tracing + online eval; không thay thế eval framework.

### 4.3. Ba quyết định kiến trúc LLM (dùng cho ADR)

| Quyết định | Chọn A khi | Chọn B khi | Ghi chú |
|---|---|---|---|
| **Prompt vs RAG vs fine-tune** | Prompt: behavior đơn giản, ít kiến thức riêng | RAG: kiến thức thay đổi, cần citation, corpus lớn | Fine-tune: cần style/format/domain reasoning ổn định, có dữ liệu chất lượng. **Không** dùng fine-tune để nhét facts mới — dùng RAG. |
| **API vs self-host** | API: team nhỏ, cần nhanh, không muốn quản GPU | Self-host: dữ liệu nhạy cảm, volume lớn, cần kiểm soát latency/cost | Self-host cần vLLM, GPU, autoscaling, ops; chỉ làm lab hoặc khi có lý do rõ. |
| **Single model vs gateway/router** | Single: MVP, 1 provider, ít traffic | Gateway/router: nhiều provider, cần fallback, cost optimization, multi-tenant | LiteLLM là default; đừng xây gateway trước khi có nhu cầu. |

### 4.4. Ngân sách cloud gợi ý

- Giai đoạn 1–2: dùng free tier + local Docker; tắt resource sau mỗi lab.
- Giai đoạn 3: dùng API LLM trả theo token, đặt budget alert; ưu tiên model nhỏ/cheap cho dev, model tốt hơn cho eval cuối.
- GPU: chỉ thuê theo giờ cho lab vLLM/LoRA (RunPod, Modal, Colab, hoặc GPU sinh viên). Không cần GPU thường trực.
- Đặt **budget alert** ngay từ tuần 1; coi cost là một phần của ops, không phải chuyện sau.

---

## 5. Lộ trình 24 tuần

### 5.1. Tổng quan

| Phase | Tuần | Trọng tâm | Sản phẩm | Gate |
|---|---|---|---|---|
| 0 | 0 | Định hướng, setup, baseline | Learning contract, repo, skills audit | Môi trường chạy được |
| 1 | 1–5 | Ops foundations | “Model API in a box” | Clean-clone deploy + rollback |
| 2 | 6–11 | MLOps core | End-to-end ML platform | Drift drill + retrain + gate |
| 3 | 12–19 | LLMOps core | Production RAG/agent | Bad-answer + injection drill |
| 4 | 20–24 | Capstone & mastery | Support copilot | “Operate without author” |

**Điều chỉnh theo trình độ:**
- Đã biết Docker/CI/CD: rút Phase 1 còn 1–2 tuần; vẫn làm “clean-clone test”.
- Đã biết MLflow/Prefect: rút Phase 2 còn 3–4 tuần; tập trung monitoring, evaluation gate, retraining.
- Đã biết RAG/eval cơ bản: rút Phase 3 còn 5–6 tuần; tập trung tracing, security, cost, agent.

> **Giữ động lực:** nếu 11 tuần MLOps đầu có vẻ dài, sau Phase 1 hãy làm 1 tuần “LLM appetizer” — RAG tối giản + 20 câu golden set + trace — rồi quay lại Phase 2. Đừng biến nó thành dự án chính.

### 5.2. Phase 0 — Tuần 0: Định hướng và baseline (6–8 giờ)

**Mục tiêu:** có môi trường, có repo, có mục tiêu rõ, có “điểm xuất phát” để đo tiến bộ.

**Việc làm:**

1. Cài Linux/WSL2, Docker, Python 3.12+, `uv`, Git, VS Code.
2. Tạo repo `ai-ops-lab` với cấu trúc:
   ```
   ai-ops-lab/
     projects/
       ml-platform/
       llm-assistant/
     labs/
     docs/
       adr/
       runbooks/
       postmortems/
       evals/
     notes/
   ```
3. Đọc 3 tài liệu ngắn:
   - Google Cloud: “MLOps: Continuous delivery and automation pipelines in machine learning”.
   - “Hidden Technical Debt in Machine Learning Systems” (NeurIPS paper).
   - Một bài tổng quan LLMOps (DeepLearning.AI hoặc Databricks).
4. Chọn domain cho 2 dự án (gợi ý: churn/demand forecasting; internal knowledge assistant).
5. Viết `docs/learning-contract.md`:
   - Mục tiêu 24 tuần.
   - 10h/tuần cam kết.
   - 2 dự án.
   - Định nghĩa “done” cho mỗi phase.
6. Chấm skills audit, lưu vào `docs/baseline.md`.
7. Cài Docker và chạy `docker run hello-world`; chưa cần compose. Compose sẽ làm ở tuần 3.

**Gate:** `docker compose up` chạy; `git push` được; viết được 1 đoạn 5 câu giải thích MLOps vs LLMOps.

---

### 5.3. Phase 1 — Tuần 1–5: Ops Foundations

**Mục tiêu:** đưa một model API nhỏ lên cloud với test, container, CI/CD, logging, metrics và rollback. Đây là nền bắt buộc trước khi học MLOps “xịn”.

> Nếu Linux/CLI hoàn toàn mới, dành thêm 3–5 ngày trước tuần 1 để làm quen terminal, file/permission, process, port, biến môi trường. Đừng học Docker khi chưa thoải mái với terminal.

| Tuần | Học | Làm / vận hành | Bằng chứng |
|---|---|---|---|
| 1 | Linux/CLI, Git workflow, Python packaging, 12-factor config | CLI batch predictor; repo hygiene; `uv`, `ruff`, `pytest`, `pre-commit`, `Makefile` | Repo public, `make test` xanh, README |
| 2 | FastAPI, Pydantic, structured logging, testing, load test | Model API `/predict`, `/health`, `/metrics`; schema validation; error handling; Locust/k6 baseline | OpenAPI docs, test coverage, latency baseline |
| 3 | Docker: layer, multi-stage, non-root, healthcheck, compose, image scan | Container hóa API; `docker compose up`; Trivy scan; giảm image size | Image chạy được, scan sạch, image size |
| 4 | CI/CD, GitHub Actions, environment/secrets, smoke test | CI lint/test/build/push GHCR; CD lên Cloud Run/Render/Fly.io; rollback commit | CI xanh, URL public, rollback demo |
| 5 | Cloud IAM, storage, managed compute, Terraform, cost | Terraform một resource (bucket/Cloud Run); logs/metrics cơ bản; cost estimate | `terraform plan/apply/destroy`, diagram, cost |

**Bài tập xuyên suốt:** “Model API in a box” — một repo clone về là chạy được, có test, có Docker, có CI, có URL, có runbook.

**Gate Phase 1 — “Clean-clone test”:**
- Một người khác clone repo và deploy trong < 30 phút chỉ dùng README.
- CI phát hiện một test bị break.
- Rollback về image trước đó được.
- Có 1 postmortem cho sự cố “container crash vì thiếu env var”.
- Trả lời được: vì sao image phải non-root? vì sao không để secret trong image? vì sao cần healthcheck?

> **Nếu Phase 1 quá tải:** bỏ Terraform khỏi tuần 5, dồn sang Phase 2 hoặc học ở mức “đọc hiểu”. Ưu tiên tuyệt đối là Docker + CI/CD + deploy + rollback. Terraform quan trọng nhưng không nên làm bạn trễ nhịp.

---

### 5.4. Phase 2 — Tuần 6–11: MLOps Core

**Mục tiêu:** xây một hệ thống ML end-to-end có thể tái lập, tự động, monitor và retrain. Dùng **MLOps Zoomcamp** làm spine, nhưng áp dụng vào dataset/domain của bạn.

| Tuần | Học | Làm / vận hành | Bằng chứng |
|---|---|---|---|
| 6 | ML system design, baseline, MLflow tracking/registry | Train 3 model (baseline + 2 cải tiến); log params/metrics/artifacts; register best | MLflow runs, model card |
| 7 | Data versioning, schema validation, reproducibility | DVC cho data; Pandera cho schema; seed; pipeline deterministic | `dvc repro` ra cùng metric trong tolerance |
| 8 | Orchestration: DAG, retry, cache, schedule | Prefect pipeline: ingest → validate → train → evaluate → register; retry demo | Flow run, retry log, schedule |
| 9 | Deployment patterns, SLO, load test, canary/shadow | Batch + online service; canary 10%; rollback theo error budget | Load test report, canary demo |
| 10 | Monitoring: RED/USE, drift, alert, runbook | Prometheus + Grafana + Evidently; alert Slack/email; dashboard 4 golden signals + model quality | Dashboard, alert screenshot, runbook |
| 11 | CI/CD/CT, evaluation gate, governance | Champion/challenger gate; drift-triggered retrain; registry promotion; audit trail | E2E pipeline, bad model bị block, postmortem |

**Dự án Phase 2 — “ML Platform” (churn/demand):**

Yêu cầu tối thiểu:
- Dataset public, có ít nhất 10K dòng; train trong < 10 phút trên laptop.
  - Gợi ý: Telco Churn, NYC Taxi, Rossmann Store Sales, UCI Adult. Chọn bài toán có metric rõ và có ý nghĩa kinh doanh.
- `make train` từ clean clone; DVC version data.
- MLflow tracking + registry; model card.
- Prefect pipeline có retry + schedule.
- FastAPI service (online) + batch job.
- Docker + CI/CD.
- Prometheus/Grafana/Evidently; alert drift.
- Retraining trigger + evaluation gate.
- ADR, runbook, postmortem, cost estimate.

Stretch (chọn 1–2):
- Canary + auto-rollback.
- A/B test hoặc shadow deployment.
- Feature store (Feast) nếu muốn đi sâu platform.
- Terraform cho toàn bộ hạ tầng.

**Gate Phase 2 — “Drift drill”:**
1. Inject dữ liệu drift vào traffic.
2. Alert phải bắn trong < 5 phút.
3. Retrain pipeline chạy.
4. Model mới bị block nếu metric giảm; model tốt được promote.
5. Rollback nếu canary fail.
6. Viết postmortem + cập nhật runbook.

---

### 5.5. Phase 3 — Tuần 12–19: LLMOps Core

**Mục tiêu:** xây một LLM app “production-grade” với eval, tracing, cost/latency, guardrails và release engineering. Dùng **LLM Zoomcamp 2026** làm spine (module 1–5), bổ sung phần security/agent/cost từ tài liệu chuyên ngành.

| Tuần | Học | Làm / vận hành | Bằng chứng |
|---|---|---|---|
| 12 | LLM app architecture, eval-first, prompt as code | Baseline RAG với pgvector + FastAPI; golden set 50–100 Q/A; prompt versioning | Eval report v0, baseline metrics |
| 13 | Retrieval: chunking, embedding, hybrid search, rerank; RAGAS | Cải thiện retrieval; error analysis; so sánh before/after | Eval report v1, failure buckets |
| 14 | OTel GenAI, tracing, LLM observability, PII | Langfuse/Phoenix; trace retrieval/LLM/tool; dashboard TTFT, p95, token, cost; redact PII | Trace của một câu trả lời sai; dashboard |
| 15 | Gateway, reliability, caching, cost/latency | LiteLLM; retry/timeout/fallback; rate limit; cache; load test; cost per 1K request | Failover demo, load test, cost report |
| 16 | OWASP LLM Top 10, guardrails, red team | Threat model; promptfoo red team; input/output guardrails; output schema | Threat model, red-team report, guardrail tests |
| 17 | Agents, MCP, tool permissions, HITL | Agent nhỏ 2–3 tool (search KB, lookup order, create ticket); permission matrix; trajectory eval | Trace, permission matrix, eval |
| 18 | Prompt vs RAG vs fine-tune; LoRA; vLLM | Quyết định bằng eval; LoRA lab trên model nhỏ; benchmark vLLM (TTFT/throughput) | Decision memo, LoRA eval, benchmark |
| 19 | Release engineering cho LLM | CI eval gate (promptfoo/RAGAS); canary prompt/model; rollback; runbook; budget alert | E2E release, rollback, runbook |

> **Nếu không có GPU:** tuần 18 chỉ cần làm decision memo + benchmark API provider. Lab LoRA/vLLM có thể làm trên Colab/RunPod theo giờ, hoặc bỏ qua — không chặn Phase 4. Điều quan trọng là hiểu tradeoff, không phải sở hữu GPU.

**Dự án Phase 3 — “Internal Knowledge Assistant”:**

Yêu cầu tối thiểu:
- Domain tài liệu công khai (chính sách công ty giả lập, FAQ khóa học, docs sản phẩm).
  - Gợi ý: DataTalks.Club FAQ, FastAPI docs, PostgreSQL docs, chính sách hoàn tiền giả lập. Không dùng dữ liệu thật của công ty khi chưa được phép.
- RAG với pgvector; hybrid search + rerank.
- Golden set 100 câu, có reference answer + relevant contexts.
- Retrieval eval: hit rate, MRR; answer eval: faithfulness, answer relevancy, context precision/recall.
- Prompt versioning + eval gate trong CI.
- Tracing + dashboard: TTFT, p95 latency, token/request, cost/request, error rate.
- Guardrails: prompt injection, PII, output schema.
- Canary prompt + rollback.
- Runbook + ít nhất 1 postmortem.
- SLO ví dụ: TTFT p95 < 1.5s; faithfulness > 0.85; cost/request < $0.01; error rate < 1%.

Stretch:
- Agent có tool lookup + HITL.
- Semantic cache.
- Fine-tune model nhỏ cho classification/routing.
- vLLM self-host cho một phần traffic.

**Gate Phase 3 — 3 drills:**
1. **Bad answer drill:** chọn một câu trả lời sai, đọc trace, xác định lỗi ở retrieval / prompt / model / guardrail, fix, thêm regression test.
2. **Injection drill:** chèn instruction độc hại vào tài liệu retrieval; hệ thống phải phát hiện hoặc không thực thi; ghi lại.
3. **Provider outage drill:** tắt provider chính; fallback hoạt động; latency/cost thay đổi được ghi lại.

---

### 5.6. Phase 4 — Tuần 20–24: Capstone & Mastery

**Mục tiêu:** tích hợp ML + LLM thành một hệ thống có thể vận hành, rồi chứng minh bằng game day và portfolio.

**Capstone gợi ý — “Support Copilot”:**
- **Classifier** (ML) dự đoán intent/priority của ticket.
- **RAG** trả lời câu hỏi chính sách.
- **Agent** tra cứu đơn hàng/tạo ticket với tool permissions.
- **Router** gửi case khó cho human (HITL).
- **Eval** phủ 4 lớp: classification, retrieval, answer, trajectory.
- **Observability** phủ cả ML model và LLM app.
- **Cost model** theo ticket, có budget alert.

| Tuần | Việc làm | Bằng chứng |
|---|---|---|
| 20 | Kiến trúc capstone; ADR; SLO; threat model; capacity/cost model; production readiness review | Architecture diagram, ADR, PRR checklist |
| 21 | Tích hợp: data pipeline + registry + RAG + agent + gateway + eval + tracing + dashboards | Hệ thống chạy end-to-end |
| 22 | Game day: provider outage, vector DB chậm, bad prompt deploy, data drift, PII leak, cost spike | Postmortem + fix + runbook update |
| 23 | Performance/cost: load test 10x, cache, route, batch, quantize | Before/after latency & cost |
| 24 | Portfolio: case study, demo video, mock interview, retro, kế hoạch 90 ngày | Portfolio + 90-day plan |

**Gate cuối — “Operate without author”:**
- Một người khác clone repo, deploy, chạy eval, rollback chỉ dùng docs.
- Game day pass: 5 sự cố, có postmortem, có fix.
- Rubric ≥ 12/16.
- Trả lời được 20 câu hỏi interview-style về tradeoff, incident, cost, security.

---

## 6. Hệ thống đánh giá mastery

### 6.1. Rubric 8 chiều (0–2 điểm/chiều)

| Chiều | 0 | 1 | 2 |
|---|---|---|---|
| Reproducibility | Không chạy lại được | Chạy được với hướng dẫn | Clean clone + one command; pinned; data versioned |
| Testing | Không có | Vài unit tests | Unit + integration + contract + eval gates |
| CI/CD | Manual | CI build/test | CD có gate, rollback, canary |
| Observability | Chỉ logs | Metrics + logs | Traces + dashboards + alerts + SLOs |
| Reliability | Không rollback | Rollback thủ công | Canary, auto-rollback, runbook, game day |
| Security | Không kiểm tra | Secrets/IAM cơ bản | Threat model, guardrails, red team, least privilege |
| Cost/performance | Không đo | Có benchmark | Cost model, optimization, budget alerts |
| Documentation | README sơ sài | README + diagram | ADR, runbook, postmortem, eval report |

**Gate:** Phase 2 ≥ 8/16; Phase 3 ≥ 10/16; Capstone ≥ 12/16.

### 6.2. Incident drills (mỗi tuần 30–60 phút)

| Drill | Cách làm | Kỹ năng |
|---|---|---|
| Missing env var | Xóa biến môi trường, deploy | Debug config, rollback |
| Bad container | Đổi base image/port | Đọc log, healthcheck |
| Data drift | Dịch distribution input | Monitoring, retrain |
| Bad model | Đăng ký model kém | Eval gate, registry |
| Provider outage | Chặn API provider | Fallback, timeout |
| Prompt regression | Đổi prompt làm giảm eval | Eval gate, canary |
| Injection | Chèn instruction trong tài liệu | Guardrails, threat model |
| Cost spike | Tăng token/loop | Budget alert, routing |
| Vector DB chậm | Thêm latency | Trace, timeout, cache |
| PII leak | Đưa PII vào prompt/log | Redaction, policy |

### 6.3. Câu hỏi tự kiểm tra cuối mỗi phase

- **Phase 1:** “Nếu container chết lúc 2h sáng, tôi biết gì trong 5 phút đầu?”
- **Phase 2:** “Làm sao biết model đang tệ đi trước khi user báo?”
- **Phase 3:** “Làm sao biết câu trả lời sai vì retrieval hay vì model?”
- **Phase 4:** “Nếu provider tăng giá gấp 3, tôi làm gì trong 1 giờ?”

### 6.4. 20 câu hỏi interview-style (tự trả lời cuối lộ trình)

**MLOps nền tảng**
1. MLOps và LLMOps khác nhau ở artifact và failure mode nào?
2. Vì sao phải version data, không chỉ version code/model?
3. Training-serving skew là gì, phát hiện thế nào?
4. Batch và online serving: chọn khi nào, tradeoff?
5. Canary và blue-green: khác gì, khi nào dùng?
6. Rollback một model cần những gì (artifact, config, traffic, database)?
7. SLO và error budget là gì? Cho ví dụ cho một API dự đoán.
8. Data drift và concept drift khác gì? Không có label thì monitor thế nào?
9. Thiết kế alert drift thế nào để ít false positive mà vẫn bắt được sự cố?

**LLMOps**
10. RAG eval: retrieval metrics và answer metrics khác gì?
11. Làm sao biết câu trả lời sai do retrieval hay do model/prompt?
12. LLM-as-judge có rủi ro gì? Giảm thiểu thế nào?
13. Golden set nên có bao nhiêu case? Cập nhật khi nào?
14. Prompt versioning và eval gate trong CI hoạt động thế nào?
15. Một trace LLM request gồm những span/attribute nào?
16. Cost per request tính thế nào? Giảm 50% mà không giảm quality bằng cách nào?
17. Prompt injection trực tiếp và gián tiếp khác gì? Phòng thủ ra sao?
18. Excessive agency là gì? Thiết kế tool permission cho agent thế nào?
19. Provider outage: fallback, timeout, retry, circuit breaker nên đặt thế nào?
20. Trong 5 phút đầu của một sự cố production, bạn kiểm tra gì và làm gì?

### 6.5. Portfolio checklist

Mỗi project (ML Platform, LLM Assistant, Capstone) nên có:

- [ ] README: problem, kiến trúc, quickstart, demo, metric, cost, tradeoff.
- [ ] `Makefile` hoặc `justfile`: `make setup/test/run/deploy/rollback`.
- [ ] `.env.example`, không commit secret.
- [ ] Architecture diagram (Mermaid hoặc PNG).
- [ ] ADR cho 3 quyết định lớn.
- [ ] Eval report hoặc load test report.
- [ ] Cost report: cost/request, cost/tháng, budget alert.
- [ ] Runbook + 1 postmortem.
- [ ] Demo video 3 phút.
- [ ] Bài blog 800–1,200 từ.
- [ ] “What I would do next” — thể hiện bạn biết giới hạn của hệ thống.

---

## 7. Tài nguyên chọn lọc

> **Cách dùng:** chọn 1 khóa chính cho mỗi phase; các tài nguyên khác chỉ mở khi dự án cần. Đừng học song song.

### 7.1. Khóa học

| Tài nguyên | Nội dung | Thời lượng | Chi phí | Dùng ở đâu |
|---|---|---|---|---|
| [**MLOps Zoomcamp**](https://github.com/DataTalksClub/mlops-zoomcamp) — DataTalks.Club | Tracking, orchestration, deployment, monitoring, CI/CD, project | ~9 tuần, 5–15h/tuần | Miễn phí | Xương sống Phase 2 |
| [**LLM Zoomcamp 2026**](https://github.com/DataTalksClub/llm-zoomcamp) — DataTalks.Club | Agentic RAG, vector search, orchestration, eval, monitoring, capstone | ~10 tuần, ~10h/tuần | Miễn phí | Xương sống Phase 3 |
| [**LLMOps**](https://www.deeplearning.ai/courses/llmops) — DeepLearning.AI | Supervised fine-tuning pipeline, versioning, safety scores, Kubeflow | 1.5h | Free/PRO | Tuần 12 orientation |
| [**LLMOps: RAG Pipelines, Evaluation, and Cost Control**](https://www.udacity.com/course/llmops-rag-pipelines-evaluation-and-cost-control--cd15156) — Udacity | RAG, Chroma, Phoenix, RAGAS, cost, gateway, guardrails, capstone | 22h | Subscription (kiểm tra access) | Deep dive Phase 3 (optional) |
| [**Large Language Model Operations (LLMOps)**](https://www.coursera.org/specializations/large-language-model-operations) — Duke/Coursera | 6 khóa: GenAI, Azure, data engineering, AWS, Databricks, open-source | ~38h | Audit/subscription | Mở rộng multi-cloud (optional) |
| [**LLMOps Concepts**](https://www.datacamp.com/courses/llmops-concepts) — DataCamp | Tổng quan lifecycle | ~1h | Free to start | Tuần 0 |
| [**Hugging Face Agents Course**](https://huggingface.co/learn/agents-course) / [**LLM Course**](https://huggingface.co/learn/llm-course) | Agent, tool use, LLM fundamentals | 10–20h | Miễn phí | Refresher/agent lab |
| [**Made With ML**](https://madewithml.com/) | MLOps fundamentals, testing, deployment | ~20h | Miễn phí | Optional Phase 1–2 |
| [**Full Stack Deep Learning**](https://fullstackdeeplearning.com/) | Deployment, monitoring, product | ~20h | Miễn phí | Optional |
| [**MLOps Specialization**](https://www.coursera.org/specializations/machine-learning-engineering-for-production-mlops) — Coursera (Andrew Ng) | MLOps lifecycle, TFX/Vertex | ~2 tháng | Subscription | Optional; một số tool đã cũ |

> **Trạng thái cohort:** MLOps Zoomcamp không có live cohort 2026 (self-paced); LLM Zoomcamp 2026 đã chạy và materials vẫn truy cập được. Dùng bản self-paced, tự đặt deadline thay vì chờ cohort.

**Không cần học hết.** Ví dụ tối giản:
- Phase 1: docs + một khóa Docker/FastAPI ngắn (nếu cần).
- Phase 2: MLOps Zoomcamp (module 1–6) + project.
- Phase 3: LLM Zoomcamp (module 1–5) + Udacity LLMOps (nếu có access).
- Phase 4: không khóa mới; chỉ build + game day.

**Map module → tuần (dùng như checklist, không nhất thiết theo thứ tự):**

| Khóa | Module | Tuần |
|---|---|---|
| MLOps Zoomcamp | 1. Intro & maturity model | 6 |
| MLOps Zoomcamp | 2. Experiment tracking & registry | 6 |
| MLOps Zoomcamp | 3. Orchestration & pipelines | 8 |
| MLOps Zoomcamp | 4. Deployment (batch/online/streaming) | 9 |
| MLOps Zoomcamp | 5. Monitoring (Prometheus/Evidently/Grafana) | 10 |
| MLOps Zoomcamp | 6. Best practices (testing, CI/CD, Terraform) | 11 |
| LLM Zoomcamp 2026 | 1. Agentic RAG | 12 |
| LLM Zoomcamp 2026 | 2. Vector search | 12–13 |
| LLM Zoomcamp 2026 | 3. Orchestration (Kestra) | 12 hoặc 19 |
| LLM Zoomcamp 2026 | 4. Evaluation | 13 |
| LLM Zoomcamp 2026 | 5. Monitoring | 14 |
| LLM Zoomcamp 2026 | 6–7. Best practices & project example | Optional |

> **Lưu ý về tool:** MLOps Zoomcamp không gắn cứng một orchestrator (các cohort trước dùng Prefect/Mage; 2025 có notes cho Airflow/Prefect). LLM Zoomcamp 2026 dùng Kestra. Lộ trình này chọn **Prefect** để có một stack Python-first xuyên suốt. Concept chuyển được: DAG, retry, schedule, dependency, observability. Đừng học cả 3 orchestrator cùng lúc.

### 7.2. Sách

| Sách | Chương nên đọc | Khi nào | Vì sao |
|---|---|---|---|
| **Designing Machine Learning Systems** — Chip Huyen | 1–2, 6–10 | Phase 1–2 | Mental model về ML system, deployment, drift, continual learning |
| **AI Engineering** — Chip Huyen | 1–4, 5–6, 9–10 | Phase 3 | Eval-first, RAG/agent, inference, architecture, feedback |
| **The LLM Engineer's Handbook** — Iusztin & Labonne | Chọn lọc 1–9 | Phase 3–4 | Ví dụ end-to-end LLM project; đọc kèm repo, chú ý chất lượng code |
| **Site Reliability Engineering** — Google | SLO, postmortem, on-call, release | Phase 2–4 | Ops mindset, incident response |
| **Reliable Machine Learning** — O'Reilly | Chọn lọc | Phase 4 | ML SRE, failure modes |
| **Machine Learning Engineering** — Andriy Burkov | Chọn lọc | Optional | Practical MLE |

**Cách đọc:** 1 chương → viết 5 bullet → áp dụng 1 ý vào project → giải thích lại 5 phút. Không đọc cover-to-cover.

**Lịch đọc gợi ý:**
- Tuần 6: *Designing ML Systems* ch 1–2.
- Tuần 9: ch 7 (deployment).
- Tuần 10: ch 8–9 (drift, continual learning).
- Tuần 11: ch 10 (infrastructure).
- Tuần 12: *AI Engineering* ch 1–4 (foundation models, evaluation).
- Tuần 13: ch 5–6 (prompt, RAG/agents).
- Tuần 15: ch 9 (inference optimization).
- Tuần 19: ch 10 (architecture, feedback).

### 7.3. Docs và chuẩn

| Chủ đề | Tài liệu |
|---|---|
| Container | [Docker Docs](https://docs.docker.com/) |
| API | [FastAPI Docs](https://fastapi.tiangolo.com/) |
| Tracking | [MLflow Docs](https://mlflow.org/docs/latest/) |
| Orchestration | [Prefect Docs](https://docs.prefect.io/) (hoặc [Dagster](https://docs.dagster.io/)/[Airflow](https://airflow.apache.org/docs/)) |
| Data version | [DVC Docs](https://dvc.org/doc) |
| Data validation | [Pandera Docs](https://pandera.readthedocs.io/) |
| Monitoring | [Prometheus](https://prometheus.io/docs/), [Grafana](https://grafana.com/docs/), [Evidently](https://docs.evidentlyai.com/) |
| IaC | [Terraform Docs](https://developer.hashicorp.com/terraform/docs) |
| CI/CD | [GitHub Actions Docs](https://docs.github.com/en/actions) |
| LLM tracing | [OpenTelemetry GenAI](https://opentelemetry.io/docs/specs/semconv/gen-ai/), [Langfuse](https://langfuse.com/docs), [Arize Phoenix](https://docs.arize.com/phoenix) |
| LLM eval | [RAGAS](https://docs.ragas.io/), [promptfoo](https://www.promptfoo.dev/docs/intro/), [DeepEval](https://docs.confident-ai.com/) |
| Gateway | [LiteLLM](https://docs.litellm.ai/) |
| Vector DB | [pgvector](https://github.com/pgvector/pgvector) |
| Serving | [vLLM Docs](https://docs.vllm.ai/) |
| Security | [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) |
| Governance | [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) (optional) |

### 7.4. Blog, newsletter, community

**Blog nên đọc:**
- Chip Huyen — chiphuyen.com
- Eugene Yan — eugeneyan.com
- Hamel Husain — hamel.dev (eval, LLM product)
- Shreya Shankar — shreyashankar.com (LLM eval, data)
- Jason Liu — jxnl.co (RAG, eval, agents)
- Simon Willison — simonwillison.net (LLM tooling)
- Netflix/Uber/Airbnb/Pinterest engineering blogs (ML platform)
- Anthropic/OpenAI/Google engineering blogs

**Community:**
- DataTalks.Club Slack (`#course-mlops-zoomcamp`, `#course-llm-zoomcamp`)
- MLOps Community Slack
- Langfuse/LangChain Discord
- AI Engineer community / local meetups
- GitHub: theo dõi MLflow, Langfuse, vLLM, promptfoo, RAGAS

**Podcast (nghe khi đi lại):**
- Latent Space
- MLOps Community Podcast
- Practical AI

### 7.5. Papers nền tảng (đọc chọn lọc)

| Paper | Năm | Vì sao đọc |
|---|---|---|
| **Hidden Technical Debt in Machine Learning Systems** | 2015 | Hiểu vì sao ML system phức tạp hơn code thường; “glue code”, pipeline jungles, feedback loops |
| **The ML Test Score** | 2017 | Checklist production readiness cho ML |
| **Challenges in Deploying Machine Learning** | 2022 | Failure modes thực tế từ industry |
| **MLOps: Overview, Definition, and Architecture** | 2023 | Khung học thuật để hệ thống hóa kiến thức |
| **OWASP Top 10 for LLM Applications** | 2025 | Threat model cho LLM app |
| **NIST AI Risk Management Framework** | 2023 | Governance, optional nếu làm enterprise |

### 7.6. Những thứ nên **bỏ qua** ở giai đoạn này

- Khóa “LLM Agents” nâng cao khi chưa có eval/tracing.
- Kubernetes chuyên sâu, service mesh, Istio khi chưa vận hành được Docker/CI.
- Distributed training (FSDP/DeepSpeed/Megatron) khi chưa có nhu cầu train model lớn.
- Chứng chỉ khi chưa có portfolio.
- Framework agent mới mỗi tuần. Chọn một, hiểu cơ chế, rồi thay.

---

## 8. Chứng chỉ và hướng sự nghiệp (optional)

### 8.1. Chứng chỉ nên cân nhắc **sau** capstone

| Chứng chỉ | Phù hợp | Ghi chú |
|---|---|---|
| **AWS Certified Machine Learning Engineer – Associate (MLA-C01/MLA-C02)** | MLOps trên AWS | AWS đang chuyển sang MLA-C02 (beta từ 29/09/2026); kiểm tra bản hiện hành trước khi đặt lịch |
| **Google Cloud Professional Machine Learning Engineer** | MLOps trên GCP | Thiên về thiết kế hệ thống, ML lifecycle |
| **Azure AI Engineer Associate (AI-102)** | LLM/AI app trên Azure | Mạnh về Azure OpenAI, search, vision |
| **Databricks Certified Generative AI Engineer Associate** | LLMOps/GenAI trên Databricks | 45 câu/90 phút, 6 domain: design, data prep, app dev, deploy, governance, eval & monitoring; có RAG, agents, MCP, guardrails, cost |
| **Databricks Certified Machine Learning Engineer Associate** | MLOps trên Databricks | Phù hợp nếu công ty dùng lakehouse |
| **CKA (Certified Kubernetes Administrator)** | Platform/K8s path | Chỉ sau khi đã vận hành Docker/CI/CD thật |
| **FinOps Certified Practitioner** | Cost/cloud financial management | Optional, nếu làm platform |

**Lưu ý:** chứng chỉ là **forcing function** để hệ thống hóa kiến thức, không phải bằng chứng năng lực vận hành. Nhà tuyển dụng ngày càng hỏi “bạn đã vận hành gì, sự cố gì, cost bao nhiêu” hơn là “bạn có chứng chỉ gì”.

### 8.2. Ba hướng sự nghiệp

| Hướng | Trọng tâm | Portfolio nên có |
|---|---|---|
| **MLOps / ML Platform Engineer** | K8s, Terraform, CI/CD, Kubeflow/KServe, feature store, distributed training | ML platform end-to-end + K8s/KServe + Terraform + load test |
| **LLMOps / AI Platform Engineer** | Gateway, eval, tracing, RAG infra, guardrails, serving, cost | LLM assistant + eval harness + observability + cost model |
| **AI Engineer (product)** | Prompt, RAG, agents, eval, product iteration | LLM app có user thật + eval + feedback loop |

Lộ trình này thiên về **AI/ML platform & ops**, nhưng đủ rộng để bạn chuyển sang AI Engineer nếu muốn.

### 8.3. 90 ngày sau lộ trình

1. Chọn 1 chuyên sâu: **eval/observability** hoặc **serving/platform**.
2. Đóng góp 1 PR cho OSS bạn đang dùng (MLflow, Langfuse, vLLM, promptfoo, RAGAS).
3. Viết 4–6 bài blog kỹ thuật từ chính project.
4. Chạy hệ thống với 10–50 user thật (đồng nghiệp, bạn bè, cộng đồng).
5. Học K8s/KServe/Argo nếu đi platform; học eval research/agent nếu đi LLMOps.
6. Thi 1 chứng chỉ nếu mục tiêu công ty yêu cầu.
7. Mentor 1 người mới — cách tốt nhất để kiểm tra mình đã hiểu.

---

## 9. Biến thể thời gian

| Bản | Thời lượng | Cách làm |
|---|---|---|
| **Sprint 12 tuần** | 18–20h/tuần | Phase 1 còn 3 tuần (bỏ IaC), Phase 2 còn 3 tuần, Phase 3 còn 4 tuần (bỏ fine-tuning/vLLM lab), capstone 2 tuần; chỉ làm 1 ML mini + 1 LLM project |
| **Standard 24 tuần** | 10h/tuần | Lộ trình mặc định trong tài liệu này |
| **Deep 36 tuần** | 6–8h/tuần | Thêm 4 tuần K8s/KServe, 2 tuần feature store, 2 tuần distributed training, 4 tuần eval research/agent nâng cao |

**Nếu bạn đi làm full-time:** chọn 24 tuần, giữ 10h/tuần, đừng cố 20h/tuần trong 2 tháng rồi bỏ.

---

## 10. Checklist bắt đầu ngay (7 ngày đầu)

- [ ] Cài Linux/WSL2, Docker, Python, `uv`, Git, VS Code.
- [ ] Tạo repo `ai-ops-lab` + README + `.gitignore`.
- [ ] Viết `docs/learning-contract.md` (mục tiêu, thời gian, 2 dự án).
- [ ] Chấm skills audit, lưu `docs/baseline.md`.
- [ ] Chọn domain + dataset/tài liệu cho 2 dự án.
- [ ] Cài Docker, chạy `docker run hello-world` (compose để tuần 3).
- [ ] Build “hello world” model API bằng FastAPI, chạy local.
- [ ] Commit + push + viết 5 dòng retro.

---

## 11. Templates đi kèm

Xem file **`MLOps-LLMOps-Templates.md`** cùng thư mục, gồm:

- ADR (Architecture Decision Record)
- Runbook
- Postmortem
- Eval report
- Production Readiness Review (PRR)
- Model card
- LLM threat model
- Cost model
- Weekly review

---

## 12. Glossary nhanh

| Thuật ngữ | Nghĩa ngắn |
|---|---|
| CI/CD | Continuous Integration/Delivery: tự động test/build/deploy mỗi thay đổi |
| IaC | Infrastructure as Code: mô tả hạ tầng bằng code (Terraform) |
| SLI / SLO / Error budget | Chỉ số đo / mục tiêu / ngân sách lỗi cho phép |
| Canary | Phát hành cho % nhỏ traffic trước |
| Blue-green | Hai môi trường, chuyển traffic khi môi trường mới sẵn sàng |
| Shadow | Chạy song song model mới nhưng không trả kết quả cho user |
| Data drift | Phân phối input thay đổi |
| Concept drift | Quan hệ input → output thay đổi |
| Model registry | Kho version model + metadata + stage |
| Artifact | File sinh ra từ pipeline (model, data, report) |
| Orchestrator / DAG | Công cụ chạy pipeline theo đồ thị phụ thuộc |
| Observability | Logs + metrics + traces để hiểu hệ thống |
| Span / Trace | Một bước / toàn bộ request qua nhiều bước |
| TTFT | Time to first token |
| Golden set | Bộ test chuẩn có đáp án/context |
| LLM-as-judge | Dùng LLM chấm output theo rubric |
| Faithfulness / Groundedness | Câu trả lời có bám context hay không |
| RAG | Retrieval-Augmented Generation |
| Prompt injection | Chèn instruction độc hại vào prompt/context |
| Guardrails | Lớp kiểm tra input/output |
| Gateway | Lớp trung gian route/fallback/limit/log LLM calls |
| HITL | Human-in-the-loop |
| MCP | Model Context Protocol — chuẩn kết nối tool/data cho agent |
| Trajectory | Chuỗi bước agent thực hiện |

---

## 13. Nguồn tham khảo chính

1. DataTalks.Club — MLOps Zoomcamp: https://github.com/DataTalksClub/mlops-zoomcamp
2. DataTalks.Club — LLM Zoomcamp: https://github.com/DataTalksClub/llm-zoomcamp
3. DataTalks.Club — LLM Zoomcamp curriculum: https://datatalks.club/docs/courses/llm-zoomcamp/curriculum/
4. DeepLearning.AI — LLMOps: https://www.deeplearning.ai/courses/llmops
5. Udacity — LLMOps: RAG Pipelines, Evaluation, and Cost Control: https://www.udacity.com/course/llmops-rag-pipelines-evaluation-and-cost-control--cd15156
6. Duke University/Coursera — LLMOps Specialization: https://www.coursera.org/specializations/large-language-model-operations
7. Chip Huyen — AI Engineering: https://www.oreilly.com/library/view/ai-engineering/9781098166298/
8. Chip Huyen — Designing Machine Learning Systems: https://www.oreilly.com/library/view/designing-machine-learning/9781098107956/
9. Paul Iusztin & Maxime Labonne — The LLM Engineer's Handbook (code repo): https://github.com/PacktPublishing/LLM-Engineers-Handbook
10. Google — Site Reliability Engineering: https://sre.google/sre-book/table-of-contents/
11. OWASP — Top 10 for LLM Applications: https://genai.owasp.org/llm-top-10/
12. OpenTelemetry — GenAI semantic conventions: https://opentelemetry.io/docs/specs/semconv/gen-ai/
13. MLflow: https://mlflow.org/docs/latest/
14. Langfuse: https://langfuse.com/docs
15. RAGAS: https://docs.ragas.io/
16. promptfoo: https://www.promptfoo.dev/docs/intro/
17. LiteLLM: https://docs.litellm.ai/
18. vLLM: https://docs.vllm.ai/
19. Evidently: https://docs.evidentlyai.com/
20. AWS — ML Engineer Associate: https://aws.amazon.com/certification/certified-machine-learning-engineer-associate/
21. Databricks — Generative AI Engineer Associate: https://www.databricks.com/learn/certification/genai-engineer-associate
22. Google Cloud — Professional ML Engineer: https://cloud.google.com/learn/certification/machine-learning-engineer
23. Microsoft — Azure AI Engineer Associate: https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-engineer/

---

*Tài liệu được biên soạn ngày 01/12/2026, dựa trên khảo sát các khóa học, sách, tài liệu chính thức và xu hướng LLMOps 2025–2026. Tool và chứng chỉ có thể thay đổi; hãy kiểm tra trang chính thức trước khi đăng ký.*
