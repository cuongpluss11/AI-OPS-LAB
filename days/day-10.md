# Ngày 10: Tracing

Phần 3: LLMOps

**Mục tiêu:** Mở một câu trả lời sai và thấy ngay bước gây lỗi.

## Học (tối đa 1 giờ)

Đọc nguồn đầu tiên, các nguồn còn lại để tra cứu.

- [DevOps Peach: Tracing với OpenTelemetry](https://devopsforpeach.dev/#observability-tracing-otel)
- [Langfuse docs](https://langfuse.com/docs)
- [LLM Zoomcamp 5: Monitoring](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/05-monitoring)
- [Quy ước OTel cho GenAI](https://github.com/open-telemetry/semantic-conventions-genai)

## Thực hành: phần lõi

- [ ] Bọc hệ thống bằng API `/ask`.
- [ ] Tạo span cho retrieval và gọi LLM, gửi tới Langfuse.
- [ ] Ghi token, chi phí và độ trễ của từng request.

## Thực hành: phần mở rộng

- [ ] Che số điện thoại và email trước khi ghi trace.
- [ ] Dashboard: p95, thời gian tới token đầu tiên, chi phí.
- [ ] Thêm nút thích hoặc không thích, gắn với trace.

## Phá, đo, giải thích

- [ ] **Phá:** Thêm 3 giây vào bước retrieval. Xem trace có chỉ ra đúng bước chậm không.
- [ ] **Đo**, ghi vào `docs/metrics.md`: p95, thời gian tới token đầu tiên, token và chi phí mỗi câu hỏi.
- [ ] **Giải thích** trong `notes/day-10.md`: Trace của một request LLM cần những span nào?

---

[← Ngày 9](day-09.md) · [Roadmap](../ROADMAP.md) · [Ngày 11 →](day-11.md)
