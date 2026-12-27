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

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- Trả lời được bằng lời của mình: *Câu trả lời sai: làm sao biết lỗi ở retrieval hay ở model?*

## Làm trên repo, không bắt buộc

Phần này chạy trên máy bạn. Để dành tới khi project cần. Cách làm từng bước: [thực hành](2-practice.md).

<details>
<summary>Danh sách việc</summary>

**Phần lõi**

- Kết hợp BM25 với vector, đo rồi nâng `MIN_HIT_RATE`.
- Chấm faithfulness và mức đúng so với đáp án mẫu bằng LLM judge.
- Tự chấm tay 20 câu rồi so với judge.

**Phá và đo**

- **Phá:** Đưa cho judge 5 câu trả lời sai nhưng viết rất tự tin. Nó bắt được mấy câu?
- **Đo**, ghi vào `docs/metrics.md`: Bảng trước và sau cho từng thay đổi, tỷ lệ judge đồng ý với bạn.

**Mở rộng**

- Thêm rerank, đo riêng.
- Thử một cách cắt đoạn khác.
- Viết eval report theo template, phân loại lỗi do retrieval, prompt hay model.

</details>

## Tra cứu thêm

- [LLM Zoomcamp 4: Evaluation](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/04-evaluation)
- [LLM Zoomcamp 6: Hybrid search và reranking](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/06-best-practices)
- [Ragas docs](https://docs.ragas.io/)

---

[← Ngày 8](../day-08/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 10 →](../day-10/README.md)
