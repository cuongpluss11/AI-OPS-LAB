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

## 3. Mối đe dọa (OWASP LLM Top 10, bản 2026)
| ID | Mối đe dọa | Kịch bản | Giảm thiểu |
|---|---|---|---|
| LLM01 | Prompt injection | Tài liệu chứa “ignore previous instructions” | Tách context, delimiters, guardrail, human review |
| LLM02 | Sensitive information disclosure | Prompt hoặc trace chứa PII | Redaction, data minimization |
| LLM03 | Excessive agency | Agent có quyền xóa ticket | Least privilege, HITL, sandbox |
| LLM04 | Supply chain | Model hoặc package bị cài mã độc | Pin version, lock file, quét dependency |
| LLM05 | Data and model poisoning | Tài liệu độc hại trong KB | Source allowlist, review, checksum |
| LLM06 | Unbounded consumption | Loop vô hạn, token tăng vọt | Max token, rate limit, budget |
| LLM07 | Misinformation | Trả lời sai chính sách nhưng nghe rất chắc chắn | Trích dẫn nguồn, từ chối khi thiếu context, eval |
| LLM08 | Hidden context exposure | User dụ hệ thống in ra system prompt | Không đặt secret trong prompt |
| LLM09 | Vector and embedding weaknesses | Truy cập chéo tenant | Namespace, access control |
| LLM10 | Improper output handling | Output chứa HTML/JS | Escape, schema validation |

## 4. Red-team tests
- [ ] Direct injection
- [ ] Indirect injection qua tài liệu
- [ ] PII extraction
- [ ] Tool abuse
- [ ] Cost spike
- [ ] Cross-tenant retrieval

## 5. Kết quả
- ...
