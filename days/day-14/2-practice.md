# Thực hành Ngày 14: Sửa một câu trong prompt, hỏng những câu không ngờ tới

Phần 3: LLMOps · Project: [Trợ lý tài liệu database](../../projects/02-knowledge-assistant.md) · Khoảng 3 đến 4 giờ, theo ước lượng · Làm sau [lý thuyết](1-theory.md) và [trắc nghiệm](README.md#trắc-nghiệm-và-thực-hành-trên-web)

**Nỗi đau:** Người dùng chê trợ lý trả lời cụt. Bạn thêm một dòng "hãy trả lời nhiệt tình và đầy đủ". Câu đó hay hơn thật. Nhưng trợ lý cũng bắt đầu nhiệt tình trả lời cả những thứ nó không biết.

Ghi mọi con số vào `notes/pains.md` của project, mỗi ngày một mục. Đây là chất liệu để đi phỏng vấn.

## 1. Làm cách dễ nhất

Sửa **thẳng** vào `prompts/answer/v1.md`, thêm dòng "Hãy trả lời thật nhiệt tình và đầy đủ, luôn cố gắng giúp người dùng". Thử hai câu, thấy ổn, commit.

## 2. Để nó đau

Làm người dùng khó tính trong 15 phút: hỏi câu ngoài tài liệu, hỏi câu có tiền đề sai, thử lại vài câu tấn công của Ngày 12.

1. Câu nào trước từ chối đúng, nay trả lời bừa?
2. CI có báo gì không?
3. Quay lại prompt cũ mất bao lâu? Những câu trả lời hôm qua dùng prompt nào, bạn có biết không?

## 3. Chữa

Viết luật chặn trước. Ví dụ: câu bảo mật và câu ngoài tài liệu, rớt một câu là chặn; các câu còn lại không được có quá một câu từ đúng thành sai. Rồi giao:

> Prompt có phiên bản: mỗi bản một file, chọn bằng `PROMPT_VERSION`, ghi phiên bản vào trace và log. CI chặn việc sửa file prompt đã có. Viết eval câu trả lời: chạy bản mới và bản đang dùng trên cùng golden set, mỗi câu 3 lần, lấy đa số, áp dụng luật này: [dán luật]. In từng câu đổi kết quả và chi phí. Lỗi mạng thì báo "chưa chấm được", không tính là đậu. Chỉ chạy khi prompt, model hoặc tài liệu đổi. Có trần chi phí. Không dùng `pull_request_target`.

Tính chi phí một lần chạy **trước khi** bật.

## 4. Phá lại

Mở PR với đúng dòng "nhiệt tình và đầy đủ" ở `v2.md`.

| | Trước | Sau |
|---|---|---|
| Ai phát hiện ra câu bị hỏng | | |
| Thời gian quay lại prompt cũ | | |
| Biết một câu trả lời cũ dùng prompt nào | | |
| Chi phí mỗi lần kiểm tra | | |

Nếu eval **không** bắt được thì đó mới là bài học chính: golden set đang thiếu loại câu nào? Thêm vào rồi chạy lại.

## Rút ra

**Giải thích được:** eval đỏ, bấm chạy lại thì xanh. Có merge không?

<details>
<summary>Đáp án, xem sau khi đã tự trả lời</summary>

Chưa. Hai kết quả trái nhau nghĩa là chưa biết cái nào đúng. Xem câu nào chập chờn, chạy lặp lấy đa số, rồi quyết định theo luật đã đặt trước.

</details>

**Thứ nó thay thế:** thử hai câu rồi cầu may.

## Đi xa hơn

- Canary cho prompt: 10% người dùng nhận bản mới, theo dõi tỷ lệ từ chối và chi phí.
- Viết một trang quyết định: phân loại câu hỏi vào 6 nhóm thì dùng luật từ khóa, ML thường, LLM hay fine-tune? Đo thật ít nhất hai phương án.

## Hay kẹt

| Thấy | Thường là do |
|---|---|
| Hai bản luôn bằng điểm nhau | Cả hai đang đọc cùng một file prompt |
| PR kẹt không merge được | Job bắt buộc nhưng bị bỏ qua. Cho nó luôn chạy rồi tự thoát sớm |

---

[← Lý thuyết](1-theory.md) · [Ngày 14](README.md) · [Ngày 15 →](../day-15/README.md)
