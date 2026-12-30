# Thực hành Ngày 6: Đổi model cho tất cả mọi người cùng một lúc

Phần 2: MLOps · Project: [Dự báo nhu cầu taxi](../../labs/ml-platform/README.md) · Khoảng 3 giờ, theo ước lượng · Làm sau [lý thuyết](1-theory.md) và [trắc nghiệm](README.md#trắc-nghiệm-và-thực-hành-trên-web)

**Nỗi đau:** Model mới qua hết bài kiểm tra. Bạn bật cho 100% người dùng. Nó lỗi 20% số request, và mọi người dùng đều là chuột bạch.

Ghi mọi con số vào `notes/pains.md` của project, mỗi ngày một mục. Đây là chất liệu để đi phỏng vấn.

## 1. Làm cách dễ nhất

**Giao cho AI:**

> Trong `labs/ml-platform`, cho API đổi model bằng biến môi trường. Thêm chế độ bài tập: model mới cố tình trả lỗi 500 cho 20% request. Viết kịch bản Locust gửi 50 request mỗi giây trong 5 phút, cuối cùng in tổng số request và số request lỗi.

## 2. Để nó đau

Tính tay trước: 50 request mỗi giây, lỗi 20%, bạn mất 3 phút mới phát hiện và đổi lại. Bao nhiêu request hỏng?

Rồi làm thật: chạy tải, đổi sang model mới, chờ tới khi **chính bạn** nhận ra từ biểu đồ hoặc log, đổi lại.

<details>
<summary>Đáp án, xem sau khi đã tự trả lời</summary>

50 × 180 × 0,2 = 1.800 request hỏng.

</details>

## 3. Chữa

Viết quy tắc dừng **trước khi** chạy: lỗi bao nhiêu thì dừng, cần tối thiểu bao nhiêu request mới được kết luận. Rồi giao:

> Cho API giữ hai model cùng lúc. `CANARY_PERCENT` quyết định phần traffic vào model mới, chia bằng cách băm `request_id`. Metric và log có nhãn `model_version`. Viết vòng lặp hỏi Prometheus mỗi 10 giây rồi quyết định chờ, dừng hay tăng, theo bảng này: [dán bảng của bạn]. Dừng là đưa `CANARY_PERCENT` về 0 ngay, không khởi động lại. Không lấy được số liệu thì không được tăng.

## 4. Phá lại

Chạy lại đúng kịch bản với canary 10%.

| | Trước | Sau |
|---|---|---|
| Thời gian từ lúc lỗi tới lúc dừng | | |
| Số request hỏng | | |
| Tỷ lệ lỗi nhìn trên biểu đồ gộp | | |
| Ai là người phát hiện | Bạn | |

## Rút ra

**Giải thích được:** vì sao "không lấy được số liệu" phải coi là chưa biết, không phải là 0 lỗi?

<details>
<summary>Đáp án, xem sau khi đã tự trả lời</summary>

Prometheus chết đúng lúc model mới đang hỏng thì hệ thống sẽ tưởng mọi thứ ổn và tăng lên 100%. Không biết thì chọn phía an toàn.

</details>

**Thứ nó thay thế:** một người ngồi canh biểu đồ sau mỗi lần phát hành.

## Đi xa hơn

- **Shadow:** gọi model mới ở nền, chỉ trả kết quả model cũ. Làm model mới chậm 3 giây, người dùng không được thấy chậm.
- **Thử bake time:** sau khi model mới nhận 100%, giữ model cũ trong bộ nhớ thêm 15 phút. Cho model mới bắt đầu lỗi ở phút thứ 5. Hệ thống có tự quay lại không, và mất bao lâu?
- Viết SLO cho API và tính số request hỏng ở trên tiêu bao nhiêu phần ngân sách tháng.

## Hay kẹt

| Thấy | Thường là do |
|---|---|
| Canary nhận 0% | Client gửi cùng một `X-Request-ID` cho mọi request |
| Dừng rồi mà vẫn lỗi | API chạy nhiều tiến trình, chỉ một tiến trình nhận lệnh |

---

[← Lý thuyết](1-theory.md) · [Ngày 6](README.md) · [Ngày 7 →](../day-07/README.md)
