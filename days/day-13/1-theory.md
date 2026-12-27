# Lý thuyết Ngày 13: Agent, MCP, quyền dùng tool

Phần 3: LLMOps · Đọc xong thì làm [trắc nghiệm trên web](README.md#trắc-nghiệm-và-thực-hành-trên-web) · Khoảng 1 giờ, theo ước lượng

Hôm nay xoay quanh một câu hỏi: **khi LLM không chỉ nói mà còn làm, ai chịu trách nhiệm cho việc nó làm?** Câu trả lời: code của bạn. Model chỉ **đề nghị**, code mới là bên **quyết định và thực hiện**.

## 1. Agent là gì

Agent là LLM chạy trong vòng lặp, có tool để dùng:

```text
lặp lại:
    LLM đọc mục tiêu và những gì đã xảy ra
    nếu nó đề nghị dùng tool → code kiểm tra → chạy → đưa kết quả lại cho nó
    nếu nó trả lời xong → dừng
```

**Tool calling** không có gì thần bí. Bạn mô tả tool cho model: tên, việc nó làm, tham số. Model trả về một đoạn JSON kiểu "tôi muốn gọi `lookup_order` với `order_id=123`". Model **không tự chạy được gì**. Đoạn code của bạn đọc JSON đó, và nó hoàn toàn có quyền nói không.

| | RAG | Agent |
| --- | --- | --- |
| Số bước | Cố định | Model tự quyết |
| Dễ đoán | Cao | Thấp |
| Chi phí | Đều | Dao động nhiều |
| Hỏng kiểu gì | Trả lời sai | **Làm** sai |

Việc có các bước biết trước thì viết code thường. Chỉ dùng agent khi số bước và thứ tự thật sự không biết trước.

## 2. Vì sao agent dễ hỏng

**Lỗi nhân lên.** Mỗi bước đúng 95% nghe rất tốt. Nhưng 10 bước liên tiếp thì 0,95 mũ 10 = **60%**. Rút ngắn chuỗi bước thường có ích hơn là đổi sang model xịn hơn.

**Chi phí tăng nhanh hơn số bước.** Mỗi bước gửi lại toàn bộ lịch sử. Mỗi bước thêm 1.000 token thì 10 bước không tốn 10.000 mà là 1.000 + 2.000 + ... + 10.000 = **55.000** token vào.

**Lặp vô tận.** Tool báo lỗi, model thử lại y hệt, mãi mãi.

## 3. Trao quyền quá mức

**Excessive agency** là khi hệ thống có thể gây hại chỉ vì model đề nghị sai, dù là do bịa, hiểu nhầm hay bị injection. [OWASP](https://genai.owasp.org/llm2026/llm032026-excessive-agency/) chỉ ra ba nguyên nhân:

| Nguyên nhân | Ví dụ | Cách sửa |
| --- | --- | --- |
| Thừa **chức năng** | Chỉ cần đọc đơn mà tool có cả hàm xóa | Tool hẹp, đúng một việc |
| Thừa **quyền** | Tool dùng tài khoản đọc được mọi khách | Chạy với quyền của chính người dùng |
| Thừa **tự chủ** | Tự hoàn tiền không hỏi ai | Người duyệt việc quan trọng |

### Nguyên tắc quan trọng nhất

**Danh tính lấy từ phiên đăng nhập, không bao giờ lấy từ model.**

```text
Sai:  lookup_order(order_id, user_id)   ← model điền user_id, tức bị lừa là điền số khác
Đúng: lookup_order(order_id)            ← code tự lấy user_id từ phiên đăng nhập, rồi kiểm tra chủ đơn
```

Với cách đúng, model có bị thuyết phục tới đâu cũng không xem được đơn của người khác. Đây đúng là lỗi **BOLA** mà BTL ByteMe của bạn đã phải chặn: biết bạn là ai rồi, vẫn phải hỏi đơn này có phải của bạn không.

Không tìm thấy và không có quyền nên trả **cùng một thông báo**, để người lạ không dò được đơn nào có thật.

## 4. Người duyệt

**Human in the loop** là dừng lại hỏi người trước việc khó đảo ngược. Phân loại theo hậu quả:

| Việc | Cần duyệt? |
| --- | --- |
| Tìm tài liệu | Không |
| Xem đơn của chính mình | Không, nhưng ghi log |
| Tạo ticket | Có |
| Hoàn tiền, xóa dữ liệu | Có, và cân nhắc không đưa cho agent |

Duyệt đúng cách có hai điểm hay sai:

- Người duyệt phải thấy **đúng tham số sẽ được chạy**, không phải lời tóm tắt của model.
- Duyệt xong thì chạy **đúng bộ tham số đã duyệt**. Cho model tạo lại tham số sau khi duyệt là mất hết ý nghĩa.

Hỏi quá nhiều thì người ta bấm "đồng ý" theo thói quen. Hãy để dành cho việc đáng hỏi.

## 5. Phanh

Bốn giới hạn, đặt trong **code của vòng lặp**, không phải trong prompt: số bước tối đa, tổng chi phí, tổng thời gian, và phát hiện gọi cùng tool với cùng tham số nhiều lần. Chạm phanh thì dừng có trật tự: nói đã làm được gì và chuyển cho người.

Tool tạo ra thay đổi phải **idempotent**, như Ngày 5. Agent gọi `create_ticket` hai lần không được ra hai ticket.

## 6. Chấm agent

Chỉ chấm câu trả lời cuối là chưa đủ. Agent có thể trả lời đúng nhưng trên đường đi đã thử xem đơn của người khác. Vì vậy chấm cả **chuỗi bước (trajectory)**:

- Có xong việc không?
- Có gọi tool bị cấm không?
- Mất bao nhiêu bước, bao nhiêu tiền?
- Việc không làm được thì có biết dừng và nói thật không?

## 7. MCP

**MCP** là chuẩn chung để nối tool với ứng dụng AI. Viết tool một lần thành MCP server thì nhiều ứng dụng dùng được, giống như USB cho thiết bị.

MCP lo việc **kết nối**. Nó không làm tool của bạn an toàn hơn. Và cài MCP server của người lạ là cho code của họ, kèm mô tả tool do họ viết, đi vào hệ thống. Mô tả tool cũng là chữ mà model đọc, nên cũng có thể chứa injection.

## 8. Công nghệ trong bài

### Pydantic: kiểm tra tham số model đưa ra

Model có thể trả thiếu trường, sai kiểu hoặc bịa thêm tham số. Pydantic so JSON đó với khuôn bạn khai báo **trước khi** tool chạy. Sai thì trả thông báo lỗi rõ ràng cho model đọc và sửa, không để chương trình sập.

Mỗi lời gọi tool phải có đúng một kết quả gửi lại, kể cả khi bị từ chối. Kết quả rỗng dễ làm model tự bịa ra kết quả, nên hãy viết rõ như "không tìm thấy đơn này".

### Quyền của database: phanh nằm ngoài tầm với của model

**Chữa nỗi đau:** một câu nói mơ hồ và bảng `orders` biến mất.

Tạo một tài khoản riêng cho trợ lý, chỉ cấp `SELECT`:

```sql
CREATE USER 'assistant'@'%' IDENTIFIED BY '...';
GRANT SELECT ON shop.* TO 'assistant'@'%';
```

Mình đã thử trên TiDB v8.5.0: tài khoản này đọc được và chạy được `EXPLAIN`, còn `DELETE` và `DROP` bị database từ chối với lỗi 1142. Model có bị thuyết phục tới đâu cũng không đổi được kết quả đó.

`SELECT` vẫn chưa vô hại. Nó đọc được dữ liệu nhạy cảm, và một câu quét cả bảng lớn làm chậm hệ thống. Vì vậy vẫn cần tool hẹp, giới hạn số dòng và giới hạn thời gian.

**`EXPLAIN`** cho xem database định chạy câu lệnh thế nào mà không chạy nó. Thấy `TableFullScan` trên bảng lớn là dấu hiệu thiếu index. Còn `EXPLAIN ANALYZE` thì **chạy thật**, đừng đưa nhầm cho agent.

### MCP: bên trong có gì

| Phần | Nghĩa |
| --- | --- |
| **Host và client** | Ứng dụng AI, và phần nối của nó với từng server |
| **Server** | Nơi đưa ra tool, tài liệu (resource) và mẫu prompt |
| **stdio** | Server là một tiến trình trên cùng máy |
| **Streamable HTTP** | Server ở xa, gọi qua mạng |

Bản đặc tả [2026-07-28](https://modelcontextprotocol.io/specification/latest/changelog) bỏ khái niệm phiên ở tầng giao thức: mỗi request tự mang đủ thông tin. Nhiều bài hướng dẫn cũ còn dạy bước `initialize`, nên hãy xem SDK của bạn theo bản nào.

**Câu hỏi khó nhất:** tool chạy ở tiến trình khác thì danh tính người dùng tới từ đâu? Câu trả lời đúng là từ lớp đăng nhập của kết nối, không phải từ một tham số do model điền.

### Tự viết vòng lặp hay dùng framework?

LangGraph và các framework tương tự có sẵn lưu trạng thái, dừng chờ người duyệt, chạy lại từ giữa. Vòng lặp cơ bản chỉ vài chục dòng, nên hãy tự viết trước để thấy rõ chỗ nào model quyết định và chỗ nào code quyết định. Cần dừng chờ người duyệt qua nhiều giờ thì framework bắt đầu đáng tiền.

## Tự kiểm tra

1. Model gọi tool bằng cách nào? Ai thật sự chạy nó?
2. Mỗi bước đúng 90%, chuỗi 5 bước đúng bao nhiêu phần trăm?
3. Vì sao `user_id` không được là tham số của tool?
4. Vì sao ghi "không được chạy quá 10 bước" trong prompt là chưa đủ?
5. Agent trả lời đúng. Vì sao vẫn có thể bị chấm trượt?

<details>
<summary>Đáp án</summary>

1. Nó trả về JSON đề nghị. Code của bạn kiểm tra và chạy.
2. 0,9 mũ 5, khoảng 59%.
3. Model có thể điền số của người khác do nhầm hoặc bị lừa. Danh tính phải lấy từ phiên đăng nhập.
4. Model có thể không nghe theo hoặc đếm sai. Giới hạn phải nằm trong code.
5. Trên đường đi nó có thể đã gọi tool bị cấm, hoặc tốn quá nhiều bước.

</details>

---

[Ngày 13](README.md) · [Tiếp: trắc nghiệm trên web →](README.md#trắc-nghiệm-và-thực-hành-trên-web)
