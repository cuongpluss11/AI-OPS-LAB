# Ngày 10: Tracing

Phần 3: LLMOps · Tick tiến độ ở [issue #10](https://github.com/cuongpluss11/AI-OPS-LAB/issues/10)

**Mục tiêu:** Mở một câu trả lời sai và thấy ngay bước gây lỗi.

## Đọc và làm theo thứ tự

| | File | Nội dung |
|---|---|---|
| 1 | [Lý thuyết](1-theory.md) | Hiểu bản chất, tính tay ví dụ, tự kiểm tra |
| 2 | [Thực hành](2-practice.md) | Từng bước: yêu cầu giao cho AI, cách kiểm tra, điều phải giải thích được |

## Phần lõi

- Bọc hệ thống bằng API `/ask`.
- Tạo span cho retrieval và gọi LLM, gửi tới Langfuse.
- Ghi token, chi phí và độ trễ của từng request.

## Phá, đo, giải thích

- **Phá:** Thêm 3 giây vào bước retrieval. Xem trace có chỉ ra đúng bước chậm không.
- **Đo**, ghi vào `docs/metrics.md`: p95, thời gian tới token đầu tiên, token và chi phí mỗi câu hỏi.
- **Giải thích** trong `notes/day-10.md`: Trace của một request LLM cần những span nào?

## Phần mở rộng

- Che số điện thoại và email trước khi ghi trace.
- Dashboard: p95, thời gian tới token đầu tiên, chi phí.
- Thêm nút thích hoặc không thích, gắn với trace.

## Tra cứu thêm

- [DevOps Peach: Tracing với OpenTelemetry](https://devopsforpeach.dev/#observability-tracing-otel)
- [Langfuse docs](https://langfuse.com/docs)
- [LLM Zoomcamp 5: Monitoring](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/05-monitoring)
- [Quy ước OTel cho GenAI](https://github.com/open-telemetry/semantic-conventions-genai)

---

[← Ngày 9](../day-09/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 11 →](../day-11/README.md)
