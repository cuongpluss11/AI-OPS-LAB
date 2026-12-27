# Thực hành Ngày 1: API báo lỗi cho người dùng mà bạn không biết gì

Phần 1: Nền tảng Ops · Project: [Trợ lý tài liệu database](../../projects/02-knowledge-assistant.md) · Khoảng 3 giờ, theo ước lượng · Làm sau [lý thuyết](2-theory.md) và [trắc nghiệm](README.md#trắc-nghiệm-và-thực-hành-trên-web)

**Nỗi đau:** Một người nhắn: "Trợ lý của bạn hỏng rồi". Bạn thử thì vẫn chạy. Họ hỏi câu gì, lúc nào, lỗi ra sao? Không ai biết. Hôm nay bạn sẽ ở đúng tình huống đó.

Ghi mọi con số vào `notes/pains.md` của project, mỗi ngày một mục. Đây là chất liệu để đi phỏng vấn.

## 1. Làm cách dễ nhất

Mở folder `db-docs-assistant`. Chạy `uv sync` và `uv run dbdocs fetch` nếu chưa làm.

**Giao cho AI:**

> Viết `src/dbdocs/api.py` bằng FastAPI: `POST /search` nhận `question`, trả 3 đoạn liên quan, và `GET /health`. Chưa thêm log hay metric. Kèm test.

Rồi nhờ AI **giấu lỗi**, trong một cuộc chat khác để bạn không thấy:

> Trong `api.py`, cài một lỗi 500 chỉ xảy ra với một kiểu câu hỏi nhất định, và một chỗ chậm 2 giây với một kiểu khác. Viết `scripts/traffic.py` gửi 200 câu hỏi trộn lẫn, trong đó khoảng 5% dính lỗi và 5% dính chậm. Script chỉ in "xong". Đừng cho tôi biết hai kiểu đó là gì.

## 2. Để nó đau

Chạy API, chạy `traffic.py`, rồi bấm giờ trả lời ba câu. Không được mở code:

1. Bao nhiêu phần trăm request bị lỗi?
2. Kiểu câu hỏi nào gây lỗi?
3. Có ai phải chờ lâu không, và họ hỏi gì?

Dừng sau 15 phút, kể cả khi chưa ra. Ghi lại bạn đã phải đoán ở những chỗ nào.

## 3. Chữa

**Giao cho AI:**

> Thêm middleware cho API: log JSON mỗi request gồm `request_id`, route, status, `duration_ms`, độ dài câu hỏi. Đếm request theo route và status, đo độ trễ bằng histogram, đưa ra ở `/metrics`. Request ném lỗi vẫn phải được đếm. Không dùng `request_id` hay câu hỏi làm label. Trả `X-Request-ID` cho client.

## 4. Phá lại

Chạy lại đúng `traffic.py`. Lần này dùng metric trước để biết có vấn đề không, rồi dùng log để biết vì sao.

| | Trước | Sau |
|---|---|---|
| Thời gian tìm ra kiểu câu gây lỗi | | |
| Thời gian tìm ra kiểu câu bị chậm | | |
| Số lần phải đoán | | |

## Rút ra

**Giải thích được:** log chỉ ghi độ dài câu hỏi, không ghi nội dung. Vì sao, và cái giá phải trả là gì?

<details>
<summary>Đáp án, xem sau khi đã tự trả lời</summary>

Câu hỏi có thể chứa thông tin riêng của người dùng. Đổi lại, bạn khó dựng lại lỗi hơn. Cách dung hòa là ghi nội dung đã che, sẽ làm ở Ngày 10.

</details>

**Thứ nó thay thế:** ngồi đoán và chờ người dùng báo.

## Đi xa hơn

- Tính p95 từ histogram rồi so với p95 tính thẳng từ log. Lệch bao nhiêu, vì sao?
- Muốn làm kỹ từng dòng code trên API dự báo taxi thì xem [bản hướng dẫn cũ](https://github.com/cuongpluss11/AI-OPS-LAB/blob/76a4ba4/days/day-01/3-practice.md).

## Hay kẹt

| Thấy | Thường là do |
|---|---|
| Request lỗi không có trong metric | Ghi metric sau khi gọi hàm, không đặt trong `finally` |
| `Duplicated timeseries` | Khai báo metric trong hàm nên bị tạo hai lần |

---

[← Lý thuyết](2-theory.md) · [Ngày 1](README.md) · [Ngày 2 →](../day-02/README.md)
