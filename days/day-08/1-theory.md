# Lý thuyết Ngày 8: RAG baseline, đo trước

Phần 3: LLMOps · Đọc xong thì làm [trắc nghiệm trên web](README.md#trắc-nghiệm-và-thực-hành-trên-web) · Khoảng 1 giờ, theo ước lượng

Hôm nay xoay quanh một câu hỏi: **làm sao để LLM trả lời theo tài liệu của bạn thay vì theo trí nhớ của nó, và làm sao biết nó trả lời tốt?** Vế đầu là RAG. Vế sau là golden set, và nó phải có **trước**.

## 1. LLM làm gì, và vì sao nó bịa

LLM nhận một đoạn chữ và đoán phần chữ tiếp theo, từng **token** một. Token là mẩu chữ, có thể là một từ hoặc một phần của từ. Tiếng Việt thường tốn nhiều token hơn tiếng Anh cho cùng một ý.

Nó được huấn luyện để viết ra thứ **nghe hợp lý**, không phải để kiểm tra sự thật. Hỏi "Peach Shop cho đổi trả mấy ngày?", nó chưa từng nghe tên shop này nhưng vẫn có thể đáp "7 ngày" rất trơn tru, vì nhiều shop như vậy. Đó là **hallucination**.

**Context window** là lượng chữ tối đa nó đọc được một lần. Mỗi lần gọi là một tờ giấy trắng: nó không nhớ lần trước, trừ khi bạn gửi lại.

## 2. RAG: cho thi mở sách

RAG (Retrieval-Augmented Generation) là tìm đoạn tài liệu liên quan, đưa cho LLM, rồi bảo nó chỉ trả lời dựa vào đó.

```text
Chuẩn bị:  tài liệu → cắt đoạn → tạo chỉ mục
Khi hỏi:   câu hỏi → tìm 3 đoạn → ghép vào prompt → LLM → câu trả lời + nguồn
```

| Từ | Nghĩa | Trong lab |
| --- | --- | --- |
| **Chunk** | Một đoạn tài liệu | Mỗi mục `##` là một đoạn, có 24 đoạn |
| **Retrieval** | Tìm đoạn liên quan | BM25 trong `retrieval.py` |
| **top-k** | Số đoạn lấy ra | 3 |
| **Citation** | Câu trả lời chỉ ra nguồn | `doi-tra#thoi-han-doi-tra` |

Vì sao không nhét hết tài liệu vào prompt? Với 24 đoạn thì làm được thật. Với 10.000 trang thì không vừa, tốn tiền mỗi câu hỏi, và thông tin cần tìm bị chìm. Nếu kho của bạn nhỏ, nhét hết là một baseline đáng thử.

## 3. Hai cách tìm

### BM25: tìm theo từ

BM25 cho điểm cao khi đoạn chứa **đúng những từ** trong câu hỏi. Từ hiếm được tính nặng hơn từ phổ biến. Nó nhanh, rẻ, không cần model, và rất giỏi tìm mã sản phẩm hay tên riêng. Điểm yếu: không hiểu từ đồng nghĩa.

Lab có câu trượt đúng kiểu này: *"Mua 200 nghìn có phải trả thêm tiền **ship** không?"*, trong khi tài liệu viết "**phí giao hàng**".

### Vector: tìm theo nghĩa

**Embedding** biến một đoạn chữ thành một dãy số, sao cho hai đoạn gần nghĩa thì hai dãy số gần nhau. Tìm kiếm là tìm những dãy số gần câu hỏi nhất, thường đo bằng góc giữa chúng (**cosine similarity**).

Nó bắt được "ship" và "giao hàng", nhưng yếu với mã số và tên riêng. **pgvector** cho PostgreSQL biết lưu và tìm vector, nên bạn không cần thêm một loại database mới.

Hai quy tắc bắt buộc: câu hỏi và tài liệu phải dùng **cùng một model** embedding, và đổi model thì phải tính lại toàn bộ.

## 4. Golden set: viết đề trước khi học

Golden set là danh sách câu hỏi có sẵn đáp án mẫu và đoạn tài liệu đúng. Lab có 33 câu, trong đó 3 câu nằm ngoài tài liệu.

**Vì sao phải viết trước khi chỉnh prompt?** Nếu chỉnh trước, bạn sẽ thử vài câu, thấy ổn rồi dừng. Sau đó bạn viết đề dựa trên những câu nó đã làm được. Giống như ra đề sau khi đã biết học sinh thuộc bài nào.

Bộ đề tốt có đủ: câu hỏi thẳng, câu diễn đạt khác tài liệu, câu cần hai đoạn, và **câu không có đáp án**. Loại cuối cùng đo khả năng nói "tôi không biết".

### Hai con số cho retrieval

- **Hit rate @3:** bao nhiêu phần trăm câu có đoạn đúng nằm trong 3 đoạn đầu.
- **MRR:** đoạn đúng đứng càng cao càng nhiều điểm. Đứng thứ nhất được 1, thứ nhì 1/2, thứ ba 1/3, trượt được 0, rồi lấy trung bình.

**Tính tay:** bốn câu có đoạn đúng đứng thứ 1, 3, trượt, 2. Hit rate là 3/4 = 0,75. MRR là (1 + 0,333 + 0 + 0,5) / 4 = 0,458.

BM25 trong lab: hit rate 0,867 (26 trên 30 câu), MRR 0,789. Chỉ có 30 câu nên **mỗi câu nặng 3,3 điểm phần trăm**. Tăng từ 0,867 lên 0,900 là đúng thêm một câu, chưa nói lên gì nhiều.

## 5. Prompt là code

Prompt quyết định hành vi như code, nên phải nằm trong file, có phiên bản, qua PR. Một prompt RAG tốt có bốn phần:

1. **Vai trò và phạm vi:** trả lời về chính sách Peach Shop.
2. **Luật:** chỉ dùng tài liệu được đưa, thiếu thì nói không biết, ghi id của đoạn đã dùng.
3. **Tài liệu:** đặt trong khung rõ ràng, có id từng đoạn.
4. **Câu hỏi.**

Yêu cầu trích dẫn có thêm một cái lợi: **code kiểm tra được**. Id trích dẫn mà không nằm trong 3 đoạn đã đưa thì chắc chắn là bịa.

## 6. Tính tiền

Trả theo token vào và token ra, token ra thường đắt hơn. Ví dụ với giá giả định 1 USD cho một triệu token vào và 5 USD cho một triệu token ra, một câu hỏi tốn 1.500 token vào và 200 token ra:

```text
1.500 × 1 / 1.000.000 + 200 × 5 / 1.000.000 = 0,0015 + 0,001 = 0,0025 USD
```

Tức 2,5 USD cho 1.000 câu. Phần lớn token vào là tài liệu, nên k = 10 thay cho k = 3 sẽ làm phần này tăng khoảng ba lần. Giá thật thì xem trang của nhà cung cấp.

## 7. Công nghệ trong bài

### pgvector: vector nằm ngay trong PostgreSQL

**Chữa nỗi đau:** người dùng hỏi "ship", tài liệu viết "phí giao hàng", và tìm theo từ thì trượt.

Bạn thêm một cột kiểu `vector(N)`, với N là số chiều của model embedding, rồi sắp xếp theo khoảng cách. Toán tử `<=>` là khoảng cách cosine: **càng nhỏ càng gần**.

Mặc định pgvector [so với mọi dòng](https://github.com/pgvector/pgvector), nên kết quả chính xác tuyệt đối nhưng chậm dần khi kho lớn. Khi đó mới thêm chỉ mục gần đúng:

| Chỉ mục | Đổi lại |
| --- | --- |
| **HNSW** | Tìm nhanh và sát hơn, nhưng tạo lâu và tốn bộ nhớ hơn |
| **IVFFlat** | Tạo nhanh, nhẹ hơn, nhưng cùng tốc độ thì kém sát hơn |

Với 150 đoạn thì không cần chỉ mục nào. Thêm vào chỉ làm kết quả kém đi mà không nhanh hơn thấy được.

### Chọn model embedding

- Tài liệu tiếng Anh, câu hỏi tiếng Việt thì phải chọn model **đa ngôn ngữ**.
- Một số model đòi thêm tiền tố như `query:` và `passage:`. Quên là chất lượng tụt mà không báo lỗi.
- Lưu **tên model** cùng dữ liệu. Tìm bằng model khác thì phải báo lỗi, vì kết quả sẽ gần như ngẫu nhiên.

### Structured output: ép LLM trả JSON

Nhắc "hãy trả JSON" trong prompt thì thỉnh thoảng vẫn ra chữ thừa. Nhiều nhà cung cấp có chế độ nhận một schema và ép câu trả lời theo đúng khuôn đó. Nó bảo đảm **đúng khuôn**, không bảo đảm **đúng sự thật**, nên code vẫn phải kiểm tra citation.

### Interface và LLM giả

Đặt lời gọi LLM sau một interface nhỏ thì test dùng được bản giả: chạy nhanh, không tốn tiền, không chập chờn. Tương tự, BM25 và vector cùng có hàm `search(query, k)` nên đổi qua lại mà không sửa code chấm điểm. Đó là mẫu **Strategy** trong môn Kiến trúc phần mềm.

### API key và giới hạn chi tiêu

Key để trong `.env`, không commit. Đặt giới hạn chi tiêu trên trang của nhà cung cấp **trước** lần gọi đầu tiên. Lỗi 429 nghĩa là gọi quá nhanh so với gói của bạn, không phải code sai.

## Tự kiểm tra

1. Vì sao LLM bịa rất tự tin?
2. BM25 thua vector ở loại câu nào, và thắng ở loại câu nào?
3. Đoạn đúng đứng thứ 2, 1, trượt, trượt. Tính hit rate và MRR.
4. Hit rate tăng từ 0,867 lên 0,900 trên 30 câu. Bạn nói gì với sếp?
5. Vì sao cần những câu ngoài tài liệu trong bộ đề?

<details>
<summary>Đáp án</summary>

1. Nó tối ưu để viết ra chữ nghe hợp lý, không có bước kiểm tra sự thật.
2. Thua khi câu hỏi dùng từ đồng nghĩa. Thắng khi hỏi mã số, tên riêng, thuật ngữ chính xác.
3. Hit rate 0,5. MRR = (0,5 + 1) / 4 = 0,375.
4. Đúng thêm một câu, chưa đủ để kết luận. Cần thêm câu hỏi.
5. Để đo hệ thống có biết từ chối không. Không có chúng thì một hệ thống luôn trả lời bừa vẫn được điểm cao.

</details>

---

[Ngày 8](README.md) · [Tiếp: trắc nghiệm trên web →](README.md#trắc-nghiệm-và-thực-hành-trên-web)
