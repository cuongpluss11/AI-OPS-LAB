# Thực hành Ngày 10: Trợ lý chậm, nhưng chậm ở bước nào?

Phần 3: LLMOps · Project: [Trợ lý tài liệu database](../../projects/02-knowledge-assistant.md) · Khoảng 3 giờ, theo ước lượng · Làm sau [lý thuyết](1-theory.md) và [trắc nghiệm](README.md#trắc-nghiệm-và-thực-hành-trên-web)

**Nỗi đau:** Người dùng than câu trả lời mất 6 giây. Bạn đoán do LLM, đổi sang model nhỏ hơn, và vẫn 6 giây. Bạn vừa tối ưu nhầm chỗ.

Ghi mọi con số vào `notes/pains.md` của project, mỗi ngày một mục. Đây là chất liệu để đi phỏng vấn.

## 1. Làm cách dễ nhất

Đưa `dbdocs ask` ra thành `POST /ask`, dùng log và metric của Ngày 1. Rồi nhờ AI giấu lỗi trong một cuộc chat khác:

> Trong luồng `/ask`, chọn ngẫu nhiên một bước và thêm 3 giây chờ, chỉ với khoảng một phần ba số câu hỏi. Chọn một bước khác và làm nó thỉnh thoảng trả sai đoạn tài liệu. Đừng cho tôi biết là bước nào.

## 2. Để nó đau

Gửi 30 câu hỏi. Chỉ dùng log và metric đang có, không mở code, trả lời trong 15 phút:

1. Bước nào chậm?
2. Những câu trả lời sai là lỗi của bước tìm kiếm hay của model?
3. Bạn định sửa gì trước, và chắc bao nhiêu phần trăm?

## 3. Chữa

Tự vẽ ra giấy các bước của một request trước, mỗi bước cần ghi gì. Rồi giao:

> Thêm OpenTelemetry vào `/ask` theo cây này: [dán cây của bạn]. Bước tìm kiếm ghi id và điểm từng đoạn. Bước LLM ghi model, token vào, token ra, chi phí. Che số điện thoại và email trước khi xuất trace, kể cả trong thông báo lỗi. Gửi tới Langfuse qua OTLP nếu có cấu hình, không thì in ra màn hình. Nơi nhận trace sập thì `/ask` vẫn phải chạy bình thường.

Dùng [Langfuse](https://langfuse.com/) bản cloud hoặc tự chạy bằng Docker.

## 4. Phá lại

Gửi lại 30 câu, trả lời lại ba câu hỏi trên bằng trace.

| | Trước | Sau |
|---|---|---|
| Thời gian tìm ra bước chậm | | |
| Phân biệt được lỗi tìm kiếm với lỗi model | | |
| Mức chắc chắn trước khi sửa | | |

Rồi hỏi một câu có số điện thoại giả. Tìm số đó trong mọi nơi lưu log và trace.

## Rút ra

**Giải thích được:** vì sao id các đoạn tìm được là thông tin quý nhất trong trace?

<details>
<summary>Đáp án, xem sau khi đã tự trả lời</summary>

Nó cho biết model đã được đọc gì. Đoạn đúng có mặt mà vẫn trả lời sai thì lỗi ở model hoặc prompt. Không có mặt thì lỗi ở bước tìm kiếm, sửa prompt là vô ích.

</details>

**Thứ nó thay thế:** đoán xem nên tối ưu chỗ nào.

## Đi xa hơn

- Bật streaming, đo thời gian tới chữ đầu tiên và tổng thời gian. Số nào đổi?
- Thêm nút không thích gắn với `trace_id`, đưa những câu bị chê vào golden set.

## Hay kẹt

| Thấy | Thường là do |
|---|---|
| Không thấy trace nào | Tiến trình tắt trước khi gửi xong |
| Các bước thành trace rời nhau | Mất context khi chạy trong luồng khác |

---

[← Lý thuyết](1-theory.md) · [Ngày 10](README.md) · [Ngày 11 →](../day-11/README.md)
