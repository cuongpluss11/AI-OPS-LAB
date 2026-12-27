# Thực hành Ngày 11: Nhà cung cấp LLM treo và kéo sập cả hệ thống

Phần 3: LLMOps · Project: [Trợ lý tài liệu database](../../projects/02-knowledge-assistant.md) · Khoảng 3 đến 4 giờ, theo ước lượng · Làm sau [lý thuyết](1-theory.md) và [trắc nghiệm](README.md#trắc-nghiệm-và-thực-hành-trên-web)

**Nỗi đau:** Nhà cung cấp LLM không chết, họ chỉ chậm. Vài phút sau, cả những trang không dùng LLM của bạn cũng đứng. Cùng tuần đó, một vòng lặp lỗi đốt hết tiền API trong một đêm.

Ghi mọi con số vào `notes/pains.md` của project, mỗi ngày một mục. Đây là chất liệu để đi phỏng vấn.

## 1. Làm cách dễ nhất

Kiểm tra lời gọi LLM trong `/ask`: nếu bạn chưa từng đặt timeout thì đang dùng giá trị mặc định của thư viện, có khi rất dài.

**Giao cho AI:**

> Viết `scripts/fake_llm.py`, một nhà cung cấp LLM giả chạy trên máy, có ba chế độ: trả lời bình thường, trả lỗi 500, và nhận kết nối rồi im lặng 60 giây. Cho `/ask` đổi địa chỉ nhà cung cấp bằng biến môi trường. Tạm bỏ timeout của lời gọi LLM.

## 2. Để nó đau

Đặt nhà cung cấp giả ở chế độ im lặng. Gửi 30 rồi 60 câu hỏi cùng lúc. Trong lúc đó, gọi `/health`. **Đoán trước:** `/health` không gọi LLM, vậy có bị ảnh hưởng không?

Lặp lại với chế độ lỗi 500. Lần nào người dùng khổ hơn?

<details>
<summary>Đáp án, xem sau khi đã tự trả lời</summary>

Mình đã thử với một API FastAPI nhỏ viết bằng hàm `def` thường: 30 câu đang treo thì `/health` vẫn nhanh. Tới 60 câu thì `/health` cũng không trả lời sau 8 giây. FastAPI chạy hàm `def` trong một nhóm luồng có giới hạn, và các câu bị treo đã chiếm hết. Đặt timeout 2 giây thì `/health` trả lời lại bình thường.

Lỗi 500 thì trả về ngay, nên hệ thống không bị nghẽn.

</details>

## 3. Chữa

Người dùng chờ tối đa 15 giây. Tự chia số đó cho timeout, số lần thử lại và model dự phòng. Rồi giao:

> Đưa mọi lời gọi LLM qua LiteLLM Router, có model dự phòng ở nhà cung cấp khác. Dùng cách chia thời gian này: [dán phép chia]. Chỉ thử lại với 429, 5xx và timeout, ở đúng một tầng. Cả hai cùng lỗi thì trả 3 đoạn tài liệu liên quan kèm lời xin lỗi. Thêm giới hạn request mỗi phút, `max_tokens`, và ngân sách USD theo ngày được kiểm tra trước khi gọi. Test đếm số lời gọi thật trong từng trường hợp.

## 4. Phá lại

| | Trước | Sau |
|---|---|---|
| `/health` khi 60 câu đang treo | | |
| Người dùng nhận được gì khi nhà cung cấp treo | | |
| Số lời gọi thật cho một câu hỏi khi có lỗi | | |
| Vòng lặp gọi 1.000 câu tốn bao nhiêu tiền | | |

Dùng nhà cung cấp giả cho dòng cuối, và nhân với giá thật.

## Rút ra

**Giải thích được:** retry có thể làm sự cố nặng hơn như thế nào?

<details>
<summary>Đáp án, xem sau khi đã tự trả lời</summary>

Ba tầng, mỗi tầng gọi tối đa 3 lần thì một cú bấm thành 27 lời gọi vào một máy chủ đang yếu. Với LLM còn mất tiền cho những lần đã sinh chữ mà bạn không nhận được.

</details>

**Thứ nó thay thế:** hy vọng nhà cung cấp không bao giờ có sự cố.

**Liên hệ KTPM:** Retry, Circuit Breaker, Throttling và Gateway Routing đều nằm trong bài này.

## Đi xa hơn

- Chạy golden set trên riêng model dự phòng. Nó kém hơn bao nhiêu?
- Thêm cache, rồi sửa một trang tài liệu. Cache có trả lại câu cũ không?

## Hay kẹt

| Thấy | Thường là do |
|---|---|
| Số lời gọi nhiều hơn dự tính | Cả SDK lẫn Router cùng thử lại |
| Chuyển dự phòng rất chậm | Timeout của một lần gọi quá dài |

---

[← Lý thuyết](1-theory.md) · [Ngày 11](README.md) · [Ngày 12 →](../day-12/README.md)
