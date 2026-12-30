# Thực hành Ngày 5: Máy tự train lúc nửa đêm và đưa model hỏng lên

Phần 2: MLOps · Project: [Dự báo nhu cầu taxi](../../labs/ml-platform/README.md) · Khoảng 3 đến 4 giờ, theo ước lượng · Làm sau [lý thuyết](1-theory.md) và [trắc nghiệm](README.md#trắc-nghiệm-và-thực-hành-trên-web)

**Nỗi đau:** Bạn đặt lịch train lúc 2 giờ sáng cho rảnh tay. Sáng dậy, log toàn chữ OK. Tới trưa mới biết model đoán sai bét, vì dữ liệu đêm qua bị lệch.

Ghi mọi con số vào `notes/pains.md` của project, mỗi ngày một mục. Đây là chất liệu để đi phỏng vấn.

## 1. Làm cách dễ nhất

**Giao cho AI:**

> Trong `labs/ml-platform`, viết `scripts/nightly.sh`: tải dữ liệu, train, chép model mới đè lên model đang chạy, in OK sau mỗi bước. Viết đơn giản nhất có thể. Thêm cờ `--shuffle-labels` cho `demand.train` để xáo trộn nhãn, chỉ dùng cho bài tập.

## 2. Để nó đau

Đoán trước kết quả từng việc rồi mới chạy:

1. Chạy với `--shuffle-labels`. Có bước nào báo lỗi không? Model nào đang được dùng?
2. Tắt mạng giữa lúc tải. Script làm gì tiếp?
3. Lấy một file dữ liệu dạng CSV thường, cắt mất nửa cuối, rồi đọc bằng pandas. Có báo lỗi không?

<details>
<summary>Đáp án, xem sau khi đã tự trả lời</summary>

1. Không bước nào báo lỗi. MAE khoảng 11,9, tệ hơn nhiều so với baseline 4,19, mà model vẫn được đưa lên.
3. Không. Mình đã thử với dữ liệu tháng 2/2020: file bị cắt vẫn đọc êm, chỉ còn 197.520 trên 398.632 dòng. File nén `.gz` bị cắt thì có báo lỗi, nên định dạng cũng quyết định bạn có biết mình đang đau hay không.

</details>

## 3. Chữa

Tự viết **luật của cổng** bằng lời trước: thế nào thì model mới được thay model cũ? Rồi giao:

> Viết lại thành pipeline Prefect: tải, kiểm tra, tạo feature, train, chấm, gate, đăng ký. Chỉ retry bước tải, tối đa 3 lần, chờ tăng dần, có jitter, không retry 404. Kiểm tra số dòng so với tháng trước. Gate chấm lại model đang chạy trên cùng tập test, và áp dụng luật này: [dán luật của bạn]. Hàm quyết định của gate không gọi mạng và có test cho từng trường hợp. Gate từ chối thì giữ model cũ và ghi rõ lý do.

## 4. Phá lại

Lặp lại ba cú phá. Thêm một cú: chạy pipeline hai lần liên tiếp.

| | Trước | Sau |
|---|---|---|
| Nhãn bị xáo trộn | | |
| Mất mạng lúc tải | | |
| Dữ liệu thiếu một nửa | | |
| Chạy hai lần, có version thừa không | | |

## Rút ra

**Giải thích được:** gate từ chối model mới thì pipeline nên báo thất bại hay thành công?

<details>
<summary>Đáp án, xem sau khi đã tự trả lời</summary>

Pipeline đã làm đúng việc, nên không phải lỗi kỹ thuật và không được retry. Nhưng phải báo cho người biết là model không đổi, và vì sao.

</details>

**Thứ nó thay thế:** dậy sớm để kiểm tra xem đêm qua có ổn không.

## Đi xa hơn

- Đặt mức thắng tối thiểu là 1% rồi 2%. Cấu hình có MAE 3,46 có qua được model 3,52 không? Tính tay trước.
- Tính sẵn dự đoán 24 giờ tới theo lô, chạy lại không sinh dòng trùng.
- Đưa MAE bằng `NaN` vào hàm quyết định của gate. Nó có từ chối không? Thêm test cho trường hợp này.
- Bật cache cho bước tạo feature với chính sách `INPUTS`, rồi thay nội dung file mà giữ nguyên tên. Bước đó có chạy lại không? Chữa bằng cách truyền thêm mã băm của file.

## Hay kẹt

| Thấy | Thường là do |
|---|---|
| Gate luôn cho qua | Alias đã đổi trước khi so, nên model mới đang so với chính nó |
| Giao diện Prefect trống | Chưa đặt `PREFECT_API_URL` |

---

[← Lý thuyết](1-theory.md) · [Ngày 5](README.md) · [Ngày 6 →](../day-06/README.md)
