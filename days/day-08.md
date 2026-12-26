# Ngày 8: RAG baseline, đo trước

Phần 3: LLMOps

**Mục tiêu:** Có câu trả lời kèm trích dẫn và có số đo.

## Học (tối đa 1 giờ)

Đọc nguồn đầu tiên, các nguồn còn lại để tra cứu.

- [LLM Zoomcamp 1: Agentic RAG](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/01-agentic-rag)
- [LLM Zoomcamp 2: Vector search](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/02-vector-search)

## Thực hành: phần lõi

- [ ] Chạy `make eval`, đọc 4 câu mà BM25 đang trượt.
- [ ] Sinh câu trả lời bằng LLM, bắt buộc có id đoạn trích dẫn. Prompt nằm trong file có phiên bản ở `prompts/`.
- [ ] Lưu embedding vào pgvector, so sánh với BM25.

## Thực hành: phần mở rộng

- [ ] Viết thêm 17 câu cho golden set, thành 50 câu.
- [ ] Viết ADR chọn provider và model.

## Phá, đo, giải thích

- [ ] **Phá:** Hỏi 5 câu ngoài tài liệu. Hệ thống phải nói không biết.
- [ ] **Đo**, ghi vào `docs/metrics.md`: Hit rate và MRR của BM25 và vector, chi phí mỗi câu hỏi.
- [ ] **Giải thích** trong `notes/day-08.md`: Vì sao viết golden set trước khi chỉnh prompt?

---

[← Ngày 7](day-07.md) · [Roadmap](../ROADMAP.md) · [Ngày 9 →](day-09.md)
