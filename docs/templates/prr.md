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
