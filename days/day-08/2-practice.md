# Thực hành Ngày 8: LLM trả lời sai với giọng rất chắc chắn

Phần 3: LLMOps · Project: [Trợ lý tài liệu database](../../projects/02-knowledge-assistant.md) · Khoảng 3 đến 4 giờ, theo ước lượng · Làm sau [lý thuyết](1-theory.md) và [trắc nghiệm](README.md#trắc-nghiệm-và-thực-hành-trên-web)

**Nỗi đau:** Bạn hỏi LLM về TiDB và nhận câu trả lời trôi chảy, tự tin, có cả số liệu. Bạn đưa nó vào tài liệu của nhóm. Một tháng sau mới có người phát hiện con số đó là của phiên bản cũ.

Ghi mọi con số vào `notes/pains.md` của project, mỗi ngày một mục. Đây là chất liệu để đi phỏng vấn.

## 1. Làm cách dễ nhất

Lấy API key của một nhà cung cấp LLM, **đặt giới hạn chi tiêu trước**, để key trong `.env`.

> Trong `db-docs-assistant`, viết lệnh `dbdocs ask "<câu hỏi>"` gọi thẳng LLM, chưa đưa tài liệu vào. Tên model và key lấy từ biến môi trường.

## 2. Để nó đau

Hỏi các câu sau, ghi câu trả lời, rồi mới mở tài liệu để chấm:

| Câu hỏi | Trang để đối chiếu |
|---|---|
| Mặc định TiDB giữ dữ liệu cũ bao lâu rồi mới dọn? | `garbage-collection-overview` |
| Một bảng TiDB có tối đa bao nhiêu cột? | `tidb-limitations` |
| TiDB có gap lock như MySQL không? | `pessimistic-transaction` |
| Một câu bịa, ví dụ hỏi về tham số không có thật | Không có trang nào |

Có câu nào sai mà nghe vẫn rất thuyết phục không? Nếu đúng hết thì hỏi tiếp cho tới khi tìm được câu sai. Bạn sẽ cần nó ở bước 4.

## 3. Chữa

**Giao cho AI:**

> Sửa `dbdocs ask`: lấy 3 đoạn từ bộ tìm kiếm, đưa vào prompt, trả JSON gồm `answer`, `citations`, `refused`. Prompt nằm ở `prompts/answer/v1.md`. Code phải kiểm tra mọi citation nằm trong 3 đoạn đã đưa. Tài liệu không có thì từ chối. LLM nằm sau một interface nhỏ để test dùng bản giả. In số token và chi phí.

## 4. Phá lại

Hỏi lại đúng những câu trên. Sau đó hỏi chính các câu đó bằng tiếng Anh và so hai lần.

| | Trước | Sau |
|---|---|---|
| Số câu sai | | |
| Số câu có nguồn để kiểm tra | | |
| Câu bịa có bị từ chối không | | |

Rồi chạy `uv run dbdocs eval`. **Nỗi đau thứ hai** hiện ra: hỏi tiếng Việt trượt nhiều hơn hẳn, vì BM25 chỉ khớp từ mà tài liệu là tiếng Anh. Ngày 9 chữa chuyện này.

## Rút ra

**Giải thích được:** citation hợp lệ đã chứng minh được câu trả lời đúng chưa?

<details>
<summary>Đáp án, xem sau khi đã tự trả lời</summary>

Chưa. Nó chỉ chứng minh model được đọc đoạn đó. Model vẫn có thể đọc sai.

</details>

**Thứ nó thay thế:** tin LLM vì nó nói nghe hay.

## Đi xa hơn

- Tự viết thêm 10 câu vào golden set, trong đó 2 câu ngoài tài liệu. Viết câu hỏi trước, tìm đoạn đúng sau.
- Xóa luật "không có thì nói không biết" khỏi prompt rồi hỏi lại câu bịa.

## Hay kẹt

| Thấy | Thường là do |
|---|---|
| Luôn từ chối | Bước tìm kiếm trượt. Xem 3 đoạn đã đưa trước khi sửa prompt |
| Lỗi 429 | Quá giới hạn gói miễn phí. Chờ hoặc giảm số lần gọi |

---

[← Lý thuyết](1-theory.md) · [Ngày 8](README.md) · [Ngày 9 →](../day-09/README.md)
