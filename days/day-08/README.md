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

## Thực hành trong project

**Nỗi đau: LLM trả lời sai với giọng rất chắc chắn.** Bạn hỏi LLM về TiDB và nhận câu trả lời trôi chảy, tự tin, có cả số liệu. Bạn đưa nó vào tài liệu của nhóm. Một tháng sau mới có người phát hiện con số đó là của phiên bản cũ.

[Làm bài này](2-practice.md) trong project [Trợ lý tài liệu database](../../projects/02-knowledge-assistant.md), khoảng 3 đến 4 giờ:

1. Làm theo cách dễ nhất.
2. Để nó hỏng và ghi lại con số.
3. Chữa, hiểu vì sao cách chữa có tác dụng.
4. Phá lại đúng kiểu cũ, so trước với sau.

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- `notes/pains.md` có số trước và sau của nỗi đau hôm nay.
- Trả lời được bằng lời của mình: *Vì sao viết golden set trước khi chỉnh prompt?*

## Tra cứu thêm

- [LLM Zoomcamp 1: Agentic RAG](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/01-agentic-rag)
- [LLM Zoomcamp 2: Vector search](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/02-vector-search)

---

[← Ngày 7](../day-07/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 9 →](../day-09/README.md)
