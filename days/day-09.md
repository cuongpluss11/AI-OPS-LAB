# Ngày 9: Cải thiện retrieval, chấm câu trả lời

Phần 3: LLMOps

**Mục tiêu:** Mỗi thay đổi có con số trước và sau.

## Học (tối đa 1 giờ)

Đọc nguồn đầu tiên, các nguồn còn lại để tra cứu.

- [LLM Zoomcamp 4: Evaluation](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/04-evaluation)
- [LLM Zoomcamp 6: Hybrid search và reranking](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/06-best-practices)
- [Ragas docs](https://docs.ragas.io/)

## Thực hành: phần lõi

- [ ] Kết hợp BM25 với vector, đo rồi nâng `MIN_HIT_RATE`.
- [ ] Chấm faithfulness và mức đúng so với đáp án mẫu bằng LLM judge.
- [ ] Tự chấm tay 20 câu rồi so với judge.

## Thực hành: phần mở rộng

- [ ] Thêm rerank, đo riêng.
- [ ] Thử một cách cắt đoạn khác.
- [ ] Viết eval report theo template, phân loại lỗi do retrieval, prompt hay model.

## Phá, đo, giải thích

- [ ] **Phá:** Đưa cho judge 5 câu trả lời sai nhưng viết rất tự tin. Nó bắt được mấy câu?
- [ ] **Đo**, ghi vào `docs/metrics.md`: Bảng trước và sau cho từng thay đổi, tỷ lệ judge đồng ý với bạn.
- [ ] **Giải thích** trong `notes/day-09.md`: Câu trả lời sai: làm sao biết lỗi ở retrieval hay ở model?

---

[← Ngày 8](day-08.md) · [Roadmap](../ROADMAP.md) · [Ngày 10 →](day-10.md)
