# Ngày 9: Cải thiện retrieval, chấm câu trả lời

Phần 3: LLMOps · Tick tiến độ ở [issue #9](https://github.com/cuongpluss11/AI-OPS-LAB/issues/9)

**Mục tiêu:** Mỗi thay đổi có con số trước và sau.

## Lý thuyết

Đọc [lý thuyết](1-theory.md), khoảng 1 giờ. Đóng bài lại, tự trả lời phần **Tự kiểm tra** ở cuối.

## Trắc nghiệm và thực hành trên web

Làm thẳng trên trình duyệt, không cần cài gì. Phần này cần đăng nhập, riêng [AIOps Peach](https://aiops.devopsforpeach.dev/) còn phải gửi yêu cầu và chờ duyệt. Chưa được duyệt thì vẫn mở được cột Đọc.

| Bài | Nội dung | Đọc | Làm |
|---|---|---|---|
| Hybrid search | BM25, vector, RRF | [Bài đọc](https://aiops.devopsforpeach.dev/learn/rag-optimization/hybrid-search/) | [Trắc nghiệm, thực hành](https://aiops.devopsforpeach.dev/#rag-optimization-hybrid-search) |
| Re-ranking | Xếp lại kết quả tìm được | [Bài đọc](https://aiops.devopsforpeach.dev/learn/rag-optimization/post-retrieval/) | [Trắc nghiệm, thực hành](https://aiops.devopsforpeach.dev/#rag-optimization-post-retrieval) |
| Chấm bằng Ragas | Faithfulness, số đo retrieval, LLM judge | [Bài đọc](https://aiops.devopsforpeach.dev/learn/llmops/evaluation-metrics/) | [Trắc nghiệm, thực hành](https://aiops.devopsforpeach.dev/#llmops-evaluation-metrics) |

## Thực hành trong project

**Nỗi đau: Sửa xong thấy "có vẻ hay hơn", thật ra tệ đi.** Bạn chỉnh vài thứ, thử ba câu, thấy ổn và đưa lên. Hai hôm sau người dùng báo những câu trước đây đúng nay lại sai. Bạn không biết do thay đổi nào.

[Làm bài này](2-practice.md) trong project [Trợ lý tài liệu database](../../projects/02-knowledge-assistant.md), khoảng 4 giờ:

1. Làm theo cách dễ nhất.
2. Để nó hỏng và ghi lại con số.
3. Chữa, hiểu vì sao cách chữa có tác dụng.
4. Phá lại đúng kiểu cũ, so trước với sau.

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- `notes/pains.md` có số trước và sau của nỗi đau hôm nay.
- Trả lời được bằng lời của mình: *Câu trả lời sai: làm sao biết lỗi ở retrieval hay ở model?*

## Tra cứu thêm

- [LLM Zoomcamp 4: Evaluation](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/04-evaluation)
- [LLM Zoomcamp 6: Hybrid search và reranking](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/06-best-practices)
- [Ragas docs](https://docs.ragas.io/)

---

[← Ngày 8](../day-08/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 10 →](../day-10/README.md)
