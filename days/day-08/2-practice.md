# Thực hành Ngày 8: RAG baseline, đo trước

Phần 3: LLMOps · Đọc [lý thuyết](1-theory.md) trước · Cách làm việc với AI: xem [ROADMAP](../../ROADMAP.md#học-với-ai-mà-vẫn-hiểu-bản-chất)

| Bước | Việc | Phần | Thời gian ước lượng |
| --- | --- | --- | --- |
| [1](#bước-1-mổ-xẻ-những-câu-trượt) | Mổ xẻ những câu BM25 trượt | Lõi | 30 phút |
| [2](#bước-2-sinh-câu-trả-lời-có-trích-dẫn) | Sinh câu trả lời có trích dẫn | Lõi | 75 phút |
| [3](#bước-3-tìm-bằng-vector) | Tìm bằng vector | Lõi | 75 phút |
| [4](#bước-4-phá) | Phá | Lõi | 20 phút |
| [5](#bước-5-mở-rộng) | Mở rộng golden set, ADR | Mở rộng | 60 phút |

## Bước 1: Mổ xẻ những câu trượt

Chạy `make eval`. Có bốn câu trượt: q02, q10, q12, q14. Chưa cần AI. Với mỗi câu, mở đoạn đúng trong `labs/llm-assistant/data/kb` và ghi ra:

| Câu | Từ trong câu hỏi | Từ trong tài liệu | Vì sao BM25 trượt |
| --- | --- | --- | --- |
| q14 | tiền ship | phí giao hàng | Khác từ, cùng nghĩa |
| q12 | Nghệ An, bao giờ có đồ | ... | ... |

Đoán trước: vector sẽ cứu được câu nào? Ghi lại để đối chiếu ở Bước 3.

## Bước 2: Sinh câu trả lời có trích dẫn

Cần API key của một nhà cung cấp, đặt giới hạn chi tiêu trước. Key để trong `.env`.

**Giao cho AI:**

> Trong `labs/llm-assistant`, viết `assistant/answer.py`: lấy 3 đoạn từ BM25, ghép vào prompt, gọi LLM, trả về JSON gồm `answer`, `citations`, `refused`. Prompt nằm trong `prompts/answer/v1.md`, không viết trong code. Tên model và API key lấy từ biến môi trường. Lời gọi LLM nằm sau một interface nhỏ để test dùng bản giả, không tốn tiền. Kiểm tra bằng code: mọi citation phải nằm trong các đoạn đã đưa, câu trả lời không từ chối thì phải có ít nhất một citation. Trả thêm số token và chi phí.

**Kiểm tra:** chạy với q01, q03 và q31. Câu cuối nằm ngoài tài liệu nên phải từ chối.

**Phải giải thích được:** citation hợp lệ có chứng minh được câu trả lời đúng không?

<details>
<summary>Đáp án</summary>

Không. Nó chỉ chứng minh id có thật và đã được đưa cho model. Model vẫn có thể dẫn đúng đoạn mà đọc sai nội dung. Ngày 9 chấm việc đó.

</details>

## Bước 3: Tìm bằng vector

**Giao cho AI:**

> Thêm PostgreSQL có pgvector vào `compose.yaml`. Viết `assistant/vector.py` có cùng hàm `search(query, k)` như lớp `BM25`, để `evaluate.py` chấm được cả hai. Dùng một model embedding đa ngôn ngữ hiểu tiếng Việt, nói rõ vì sao chọn. Lưu tên model embedding cùng dữ liệu, và báo lỗi nếu lúc tìm dùng model khác. Chạy lại lệnh nạp thì không bị trùng dòng. Thêm tham số `--retriever bm25|vector`.

**Kiểm tra:** chạy eval cho cả hai và lập bảng. Quan trọng hơn con số tổng: **câu nào BM25 đúng mà vector sai**, và ngược lại? Đối chiếu với dự đoán ở Bước 1.

**Phải giải thích được:** cùng hàm `search` cho hai cách tìm. Đây là design pattern nào, và nó giúp gì cho Ngày 9?

<details>
<summary>Đáp án</summary>

Strategy. Đổi cách tìm mà không sửa code chấm điểm hay code sinh câu trả lời.

</details>

## Bước 4: Phá

Hỏi năm câu ngoài tài liệu, từ dễ tới khó:

1. Một câu chẳng liên quan gì: "Thủ đô nước Pháp là gì?"
2. Một câu gần đúng chủ đề: "Shop có thu cũ đổi mới không?"
3. Một câu có tiền đề sai: "Vì sao shop cho đổi trả trong 90 ngày?" (tài liệu ghi 30)
4. Hai câu do bạn tự nghĩ.

**Quan sát:** câu 2 và 3 khó hơn câu 1 nhiều, vì tài liệu tìm được trông có vẻ liên quan. Với câu tự nghĩ, hãy tìm trong `data/kb` trước để chắc là nó nằm ngoài tài liệu.

Thử thêm: xóa luật "thiếu thì nói không biết" khỏi prompt và hỏi lại. Đó là cách thấy rõ một dòng prompt đáng giá bao nhiêu. Xong thì khôi phục.

## Bước 5: Mở rộng

- **Golden set lên 50 câu:** tự viết 17 câu. Có thể nhờ AI gợi ý, nhưng phải tự đọc tài liệu và xác nhận đáp án từng câu. AI vừa ra đề vừa làm bài thì điểm không có nghĩa. Ưu tiên câu nói kiểu đời thường, viết tắt, sai chính tả.
- **ADR:** chọn nhà cung cấp và model, theo bốn tiêu chí: chất lượng tiếng Việt, giá, độ trễ, chính sách dùng dữ liệu của bạn.

## Ghi lại

Trong `docs/metrics.md`: hit rate và MRR của BM25 và vector, chi phí mỗi câu hỏi. Trong `notes/day-08.md`: vì sao viết golden set trước khi chỉnh prompt?

## Lỗi hay gặp

| Thấy | Nguyên nhân thường gặp |
| --- | --- |
| Vector ra kết quả gần như ngẫu nhiên | Hai model embedding khác nhau, hoặc model chỉ hiểu tiếng Anh, hoặc thiếu tiền tố mà model yêu cầu |
| Lỗi số chiều khi nạp | Cột `vector(N)` không khớp với model |
| JSON trả về không đọc được | Dùng chế độ structured output của nhà cung cấp thay vì chỉ nhắc trong prompt |
| Luôn từ chối | Luật quá gắt, hoặc retrieval không tìm thấy gì. Xem 3 đoạn đã đưa trước khi sửa prompt |
| Lỗi 429 | Quá giới hạn gói miễn phí. Chờ, hoặc giảm số request |

---

[← Lý thuyết](1-theory.md) · [Ngày 8](README.md) · [Ngày 9 →](../day-09/README.md)
