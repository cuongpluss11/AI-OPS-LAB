# Ngày 8: RAG baseline, đo trước

Phần 3: LLMOps · Tick tiến độ ở [issue #8](https://github.com/cuongpluss11/AI-OPS-LAB/issues/8)

**Mục tiêu:** Có câu trả lời kèm trích dẫn và có số đo.

## Lý thuyết

Đọc [lý thuyết](1-theory.md), khoảng 1 giờ. Đóng bài lại, tự trả lời phần **Tự kiểm tra** ở cuối.

## Trắc nghiệm và thực hành trên web

Làm thẳng trên trình duyệt, không cần cài gì. Phần này cần đăng nhập, riêng [AIOps Peach](https://aiops.devopsforpeach.dev/) còn phải gửi yêu cầu và chờ duyệt. Chưa được duyệt thì vẫn mở được cột Đọc.

| Bài | Nội dung | Đọc | Làm |
|---|---|---|---|
| Lý thuyết RAG | RAG, fine-tune hay prompt | [Bài đọc](https://aiops.devopsforpeach.dev/learn/ai-foundations/rag-theory/) | [Trắc nghiệm, thực hành](https://aiops.devopsforpeach.dev/#ai-foundations-rag-theory) |
| Kiến trúc RAG hiện đại | Các bước của một hệ thống RAG | [Bài đọc](https://aiops.devopsforpeach.dev/learn/ai-foundations/modern-rag-architecture/) | [Trắc nghiệm, thực hành](https://aiops.devopsforpeach.dev/#ai-foundations-modern-rag-architecture) |

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- Trả lời được bằng lời của mình: *Vì sao viết golden set trước khi chỉnh prompt?*

## Làm trên repo, không bắt buộc

Phần này chạy trên máy bạn. Để dành tới khi project cần. Cách làm từng bước: [thực hành](2-practice.md).

<details>
<summary>Danh sách việc</summary>

**Phần lõi**

- Chạy `make eval`, đọc 4 câu mà BM25 đang trượt.
- Sinh câu trả lời bằng LLM, bắt buộc có id đoạn trích dẫn. Prompt nằm trong file có phiên bản ở `prompts/`.
- Lưu embedding vào pgvector, so sánh với BM25.

**Phá và đo**

- **Phá:** Hỏi 5 câu ngoài tài liệu. Hệ thống phải nói không biết.
- **Đo**, ghi vào `docs/metrics.md`: Hit rate và MRR của BM25 và vector, chi phí mỗi câu hỏi.

**Mở rộng**

- Viết thêm 17 câu cho golden set, thành 50 câu.
- Viết ADR chọn provider và model.

</details>

## Tra cứu thêm

- [LLM Zoomcamp 1: Agentic RAG](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/01-agentic-rag)
- [LLM Zoomcamp 2: Vector search](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/02-vector-search)

---

[← Ngày 7](../day-07/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 9 →](../day-09/README.md)
