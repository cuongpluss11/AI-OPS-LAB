# Lý thuyết Ngày 9: Cải thiện retrieval, chấm câu trả lời

Phần 3: LLMOps · Đọc xong thì làm [trắc nghiệm trên web](README.md#trắc-nghiệm-và-thực-hành-trên-web) · Khoảng 1 giờ, theo ước lượng

Hôm nay xoay quanh một câu hỏi: **bạn sửa một thứ và thấy "có vẻ hay hơn", nhưng nó hay hơn thật không?** Không đo thì mỗi lần sửa chỉ là đổi từ sai kiểu này sang sai kiểu khác.

## 1. Câu trả lời sai: lỗi ở đâu?

RAG có hai nửa, và phải biết hỏng ở nửa nào trước khi sửa.

| Đoạn đúng có trong kết quả tìm? | Câu trả lời đúng? | Lỗi ở |
| --- | --- | --- |
| Không | Sai | **Retrieval.** Sửa prompt vô ích |
| Có | Sai | **Generation:** prompt hoặc model |
| Có | Đúng | Ổn |
| Không | Đúng | Đáng ngờ. Model đoán trúng, hoặc nhãn trong golden set thiếu |

Mẹo để tách hai nửa: đưa thẳng đoạn đúng cho model. Nếu lúc này nó trả lời đúng thì lỗi nằm ở retrieval.

## 2. Kết hợp hai cách tìm

BM25 giỏi từ chính xác, vector giỏi nghĩa. **Hybrid search** dùng cả hai. Vấn đề là điểm của chúng khác thang đo: BM25 cho ra 12,4 còn cosine cho ra 0,81, không cộng được.

**RRF (Reciprocal Rank Fusion)** bỏ qua điểm, chỉ nhìn **thứ hạng**:

```text
điểm = tổng của 1 / (60 + thứ hạng)
```

**Tính tay:**

| Đoạn | Hạng BM25 | Hạng vector | Điểm RRF |
| --- | --- | --- | --- |
| A | 1 | 10 | 1/61 + 1/70 = 0,0307 |
| B | 3 | 3 | 1/63 + 1/63 = 0,0317 |

B thắng, vì cả hai cách tìm đều đồng ý nó khá tốt. Số 60 làm cho hạng nhất không áp đảo quá mức.

## 3. Rerank: đọc kỹ vòng hai

Embedding tính riêng cho câu hỏi và cho tài liệu, nên nhanh mà hơi thô. **Reranker** đọc **cả hai cùng lúc** rồi chấm mức liên quan, chính xác hơn nhưng chậm. Vì vậy người ta làm hai vòng: vòng một lấy 20 đoạn cho nhanh, vòng hai chấm kỹ 20 đoạn đó để chọn 3.

Rerank không cứu được đoạn mà vòng một đã bỏ sót.

## 4. Cắt đoạn

| Đoạn quá to | Đoạn quá nhỏ |
| --- | --- |
| Lẫn nhiều ý, embedding mờ nghĩa, tốn token | Mất ngữ cảnh: "trong vòng 30 ngày" mà không biết của việc gì |

Lab cắt theo mục `##`, và giữ tiêu đề trong đoạn. Đây là cách hợp lý khi tài liệu có cấu trúc rõ.

## 5. Chấm câu trả lời

Không so chuỗi được, vì "30 ngày" và "một tháng kể từ khi nhận" đều đúng. Có ba câu hỏi riêng biệt:

| Tiêu chí | Câu hỏi | So với |
| --- | --- | --- |
| **Faithfulness** | Có bịa thêm gì ngoài tài liệu không? | Các đoạn đã đưa |
| **Correctness** | Có đúng không? | Đáp án mẫu |
| **Từ chối đúng lúc** | Câu ngoài tài liệu có nói không biết không? | Nhãn trong golden set |

Một câu có thể trung thành mà vẫn sai: nó bám sát đoạn tài liệu, nhưng đó là đoạn không đúng.

### LLM judge

Dùng một LLM chấm bài theo tiêu chí viết sẵn. Nhanh và rẻ hơn người, nhưng judge cũng là một model nên cũng sai. Những thiên lệch hay gặp:

- Thích câu **dài** và **tự tin**.
- Khi so hai câu, thích câu đứng **trước**.
- Dễ dãi với văn phong **giống mình**.

Cách giảm: hỏi đạt hay không đạt thay vì điểm 1 đến 10, tách mỗi lần một tiêu chí, bắt nêu lý do kèm câu trích, và dùng model khác với model trả lời.

### Ai chấm giám khảo?

Bạn. Tự chấm tay 20 câu **trước khi** xem điểm của judge, rồi so. Nhưng cẩn thận với con số đồng ý:

> 20 câu, 18 câu tốt, 2 câu xấu. Một judge lúc nào cũng nói "đạt" sẽ đồng ý với bạn 90%, mà không bắt được câu xấu nào.

Vì vậy phải xem riêng: **trong những câu bạn cho là xấu, judge bắt được bao nhiêu?** Nếu bộ 20 câu có quá ít câu xấu thì cố tình tạo thêm.

## 6. Kỷ luật thí nghiệm

1. Đổi **một** thứ mỗi lần.
2. Ghi bảng trước và sau, kể cả lần tệ đi.
3. Xem từng câu thay đổi, không chỉ số tổng. Tổng đứng yên có thể là cứu ba câu và làm hỏng ba câu khác.
4. Tốt lên thì **nâng ngưỡng** trong CI, để lần sau không ai kéo nó xuống mà không biết. Không bao giờ hạ ngưỡng để CI xanh.
5. Chỉnh mãi trên một bộ đề thì sẽ học tủ bộ đề đó. Thỉnh thoảng thêm câu mới từ người dùng thật.

## 7. Công nghệ trong bài

### RRF trong code: vì sao mỗi bên lấy 10 đoạn

Muốn giữ 3 đoạn thì đừng chỉ lấy 3 từ mỗi bên. Đoạn đứng thứ 5 ở cả hai bên có thể đáng tin hơn đoạn đứng thứ 2 ở một bên, nhưng nếu chỉ lấy 3 thì bạn không bao giờ thấy nó. Lấy rộng rồi mới trộn.

Đọc kết quả thì đừng dừng ở con số tổng. Hãy xem **câu nào được cứu và câu nào bị hỏng**. Tổng không đổi có thể là cứu hai câu và làm hỏng hai câu khác.

### Cross-encoder: model đứng sau rerank

| | Embedding | Cross-encoder |
| --- | --- | --- |
| Đọc thế nào | Đọc câu hỏi và đoạn **riêng** | Đọc câu hỏi và đoạn **cùng lúc** |
| Tính sẵn được không | Được | Không, phải tính lúc hỏi |
| Dùng cho | Lọc nhanh cả kho | Sắp lại vài chục đoạn |

Vì chậm hơn, nó luôn đứng ở vòng hai. Khi đo rerank, phải ghi cả độ trễ tăng thêm. Kho nhỏ mà lấy 20 đoạn thì gần như lấy hết, con số đẹp ở đó chưa nói gì cho kho lớn.

### Judge trong code

- **Hai tiêu chí, hai lần chấm.** Gộp "bám tài liệu" và "đúng đáp án" vào một điểm thì không biết sửa gì.
- **Bắt trích nguyên văn** rồi dùng code kiểm tra câu trích có thật. Judge cũng là LLM nên cũng bịa được lý do.
- **Prompt của judge cũng có phiên bản.** Đổi cách chấm thì điểm cũ và mới không so được với nhau.
- **Model chấm cấu hình riêng** với model trả lời, để đổi cái này không vô tình đổi cái kia.

### Có sẵn công cụ, vì sao vẫn tự viết?

Ragas, DeepEval và phần chấm điểm của Langfuse đều có sẵn các tiêu chí kiểu này. Chúng tiện khi bạn đã hiểu mình đang đo gì. Tự viết một judge trước giúp bạn biết con số từ đâu ra, và biết khi nào không nên tin nó.

### Eval report

Một trang phân loại từng câu sai: do tìm kiếm, do prompt hay do model. Bảng này cho biết ngày mai nên sửa gì, thay vì sửa thứ mình thích.

## Tự kiểm tra

1. Đoạn đúng nằm trong 3 đoạn tìm được, nhưng câu trả lời sai. Sửa ở đâu?
2. Vì sao không cộng điểm BM25 với điểm cosine?
3. Câu trả lời trung thành với tài liệu có thể sai không?
4. Judge đồng ý với bạn 90%. Bạn cần hỏi thêm gì?
5. Hit rate không đổi sau khi sửa. Có chắc là không có gì xảy ra không?

<details>
<summary>Đáp án</summary>

1. Ở prompt hoặc model, không phải retrieval.
2. Hai thang đo khác nhau, cách nào có số to hơn sẽ lấn át. RRF dùng thứ hạng nên tránh được.
3. Có, khi đoạn được đưa vào không phải đoạn đúng, hoặc tài liệu đã cũ.
4. Trong những câu tôi chấm là xấu, judge bắt được mấy câu?
5. Không. Có thể vài câu được cứu và vài câu khác bị hỏng. Phải xem từng câu.

</details>

---

[Ngày 9](README.md) · [Tiếp: trắc nghiệm trên web →](README.md#trắc-nghiệm-và-thực-hành-trên-web)
