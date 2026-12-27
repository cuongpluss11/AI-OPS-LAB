# Lý thuyết Ngày 11: Gateway, độ tin cậy, chi phí

Phần 3: LLMOps · Đọc xong thì làm [trắc nghiệm trên web](README.md#trắc-nghiệm-và-thực-hành-trên-web) · Khoảng 1 giờ, theo ước lượng

Hôm nay xoay quanh một câu hỏi: **nhà cung cấp LLM sập lúc 9 giờ tối, người dùng của bạn thấy gì?** Bạn không sửa được máy chủ của họ. Bạn chỉ quyết định được hệ thống của mình phản ứng ra sao.

## 1. Vì sao cần một cái cổng ở giữa

**LLM gateway** là một lớp nằm giữa ứng dụng và các nhà cung cấp. Mọi lời gọi đi qua đó, nên những việc sau chỉ làm một lần: giữ key, đặt giới hạn, thử lại, chuyển model dự phòng, tính tiền.

Đây chính là hai mẫu **Gateway Routing** và **Gateway Offloading** bạn học trong môn Kiến trúc phần mềm. Bài toán giống hệt, chỉ khác backend là LLM.

**LiteLLM** làm việc này và cho gọi nhiều nhà cung cấp bằng một kiểu API. Có hai cách dùng: thư viện ngay trong ứng dụng, hoặc một máy chủ proxy riêng. Cổng cũng là một **điểm hỏng chung**: nó sập thì mọi thứ sập.

## 2. Bốn lớp chống đỡ

### Timeout: đừng đợi mãi

Không có timeout thì mỗi request treo giữ một luồng, hết luồng là cả ứng dụng đứng, kể cả phần không dùng LLM. Một nhà cung cấp **chậm** nguy hiểm hơn một nhà cung cấp **chết hẳn**, vì chết thì báo lỗi ngay.

Hãy đặt **tổng ngân sách thời gian**: người dùng chờ tối đa 15 giây, thì timeout một lần gọi, số lần thử lại và model dự phòng cộng lại phải nằm trong 15 giây đó.

### Retry: chỉ với lỗi tạm thời

Nguyên tắc như Ngày 5: chờ tăng dần, có jitter. Với LLM, 429 và 5xx thì thử lại, 400 và 401 thì không.

**Retry làm sự cố nặng hơn như thế nào?** Nếu ba tầng (trình duyệt, ứng dụng, gateway) mỗi tầng thử 3 lần, một cú bấm thành 3 × 3 × 3 = **27** lời gọi vào một máy chủ đang hấp hối. Đó là **retry storm**. Cách chữa: chỉ retry ở **một** tầng, và giới hạn tổng số lần thử lại.

Với LLM, retry còn **tốn tiền**: lần gọi trước có thể đã sinh xong chữ và đã bị tính tiền, chỉ là bạn không nhận được.

### Circuit breaker: ngừng gọi thứ đã hỏng

Giống cầu dao điện:

| Trạng thái | Hành vi |
| --- | --- |
| **Đóng** | Cho gọi bình thường, đếm lỗi |
| **Mở** | Lỗi quá ngưỡng thì từ chối ngay, không gọi nữa |
| **Nửa mở** | Sau một lúc, cho vài request thử. Ổn thì đóng lại |

Retry hy vọng *lần sau sẽ được*. Circuit breaker thừa nhận *đang hỏng, đừng cố nữa*. LiteLLM có cơ chế gần giống, gọi là **cooldown**: một model lỗi quá số lần cho phép thì bị cho nghỉ một thời gian.

### Fallback: có phương án khác

```text
model chính → thử lại → model dự phòng → câu trả lời xin lỗi có ích
```

LiteLLM [thử lại model chính trước, hết lượt mới sang dự phòng](https://docs.litellm.ai/docs/proxy/reliability).

- Dự phòng nên ở **nhà cung cấp khác**. Cùng một nhà thì có thể sập cùng lúc.
- Phải **chạy golden set trên model dự phòng** từ trước. Prompt hợp với model này chưa chắc hợp với model kia.
- Nấc cuối cùng là **giảm chức năng có chủ đích** (graceful degradation): "Trợ lý đang bận, đây là ba mục tài liệu liên quan." Phần tìm kiếm của bạn vẫn chạy, vì nó không cần LLM.

## 3. Giới hạn

| Giới hạn | Chặn chuyện gì |
| --- | --- |
| `max_tokens` mỗi câu trả lời | Một câu dài vô tận |
| Số request mỗi phút | Một người hoặc một con bot chiếm hết |
| Ngân sách theo ngày | Vòng lặp lỗi chạy cả đêm |

Quy tắc: **hạn mức cứng phải nằm trong đường đi của request.** Email cảnh báo lúc 3 giờ sáng không chặn được đồng nào. Đặt cả ở phía nhà cung cấp, làm lưới an toàn cuối.

## 4. Chi phí

```text
chi phí tháng = số request × (token vào × giá vào + token ra × giá ra) × (1 + tỷ lệ gọi lại)
```

Các cách giảm, theo thứ tự nên thử:

1. Bớt token thừa: k nhỏ hơn, prompt gọn hơn, trả lời ngắn hơn.
2. Cache câu hỏi trùng.
3. Prompt caching của nhà cung cấp: phần đầu prompt giống nhau được tính rẻ hơn. Đặt phần cố định lên đầu, câu hỏi xuống cuối.
4. Câu dễ dùng model nhỏ (routing).

Mỗi cách đều phải chạy lại golden set. Rẻ hơn mà sai nhiều hơn thì chưa chắc là tiết kiệm.

### Cache và cái bẫy

- **Cache chính xác:** cùng câu, cùng kết quả. An toàn.
- **Cache theo nghĩa:** câu gần giống thì dùng lại. "Phí ship **trong** nước" và "phí ship **ngoài** nước" rất gần nhau về vector, nhưng đáp án khác hẳn.

Khóa cache phải gồm **phiên bản prompt, tên model và phiên bản tài liệu**. Thiếu một thứ là đổi chính sách rồi mà vẫn trả lời theo bản cũ. Nếu câu trả lời phụ thuộc vào người dùng thì phải có cả mã người dùng, nếu không sẽ lộ dữ liệu của người này cho người kia.

## 5. Gateway cũng cần được bảo vệ

Nó giữ mọi API key nên là mục tiêu lớn. Tháng 3/2026, hai phiên bản LiteLLM trên PyPI (1.82.7 và 1.82.8) bị [chèn mã độc](https://docs.litellm.ai/blog/security-update-march-2026) đánh cắp thông tin đăng nhập. Vì vậy: khóa phiên bản bằng `uv.lock`, không tự động lên bản mới ngay khi vừa ra, và mỗi môi trường dùng key riêng với quyền tối thiểu.

## Tự kiểm tra

1. Vì sao chậm nguy hiểm hơn chết hẳn?
2. Hai tầng, mỗi tầng gọi tối đa 4 lần. Tệ nhất là bao nhiêu lời gọi?
3. Retry và circuit breaker khác nhau ở đâu?
4. Model dự phòng cần chuẩn bị gì trước khi có sự cố?
5. Vừa sửa tài liệu mà trợ lý vẫn trả lời như cũ. Nghi gì?

<details>
<summary>Đáp án</summary>

1. Request treo giữ tài nguyên, dồn lại làm sập cả phần không liên quan. Chết hẳn thì lỗi trả về ngay.
2. 4 × 4 = 16.
3. Retry cho rằng lỗi sẽ sớm hết nên thử lại. Circuit breaker cho rằng lỗi còn kéo dài nên ngừng gọi.
4. Key riêng, đã chạy golden set, biết nó kém hơn bao nhiêu, và đã thử chuyển sang thật.
5. Cache không có phiên bản tài liệu trong khóa, hoặc chưa nạp lại chỉ mục.

</details>

---

[Ngày 11](README.md) · [Tiếp: trắc nghiệm trên web →](README.md#trắc-nghiệm-và-thực-hành-trên-web)
