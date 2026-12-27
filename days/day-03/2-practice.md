# Thực hành Ngày 3: Bản mới hỏng và không có đường lui

Phần 1: Nền tảng Ops · Project: [Trợ lý tài liệu database](../../projects/02-knowledge-assistant.md) · Khoảng 3 đến 4 giờ, theo ước lượng · Làm sau [lý thuyết](1-theory.md) và [trắc nghiệm](README.md#trắc-nghiệm-và-thực-hành-trên-web)

**Nỗi đau:** Tối thứ Sáu bạn đưa bản mới lên. Nó hỏng. Bản cũ đã bị ghi đè, và người dùng đang chờ trong lúc bạn sửa. Hôm nay bạn đếm xem mỗi phút lúng túng tốn bao nhiêu request.

Ghi mọi con số vào `notes/pains.md` của project, mỗi ngày một mục. Đây là chất liệu để đi phỏng vấn.

## 1. Làm cách dễ nhất

Dùng image của Ngày 2. Deploy theo kiểu thẳng tay: dừng container cũ, chạy container mới cùng cổng.

Ở một terminal khác, đóng vai người dùng gọi liên tục:

```bash
while true; do
  curl -s -m 2 -o /dev/null -w '%{http_code}\n' localhost:8000/health
  sleep 0.5
done | tee /tmp/users.log
```

`000` nghĩa là không kết nối được.

## 2. Để nó đau

1. Deploy một bản **tốt** theo kiểu thẳng tay. Đếm số dòng `000`. Ngay cả khi không có lỗi, người dùng vẫn bị ảnh hưởng.
2. Deploy một bản **hỏng**: build image với đường dẫn tài liệu sai. Bấm giờ từ lúc hỏng tới lúc người dùng dùng lại được, chỉ dựa vào trí nhớ của bạn.
3. Làm một bản hỏng khó hơn: `/health` vẫn trả 200 nhưng `/search` lỗi. Bao lâu thì bạn nhận ra?

## 3. Chữa

**Giao cho AI:**

> Viết `scripts/deploy.sh <tag>` và `scripts/rollback.sh`. Đặt Caddy phía trước hai container. Deploy thì chạy bản mới ở cổng phụ, gọi `scripts/smoke.sh` kiểm tra `/health` và một câu `/search` thật, đạt mới chuyển traffic sang, giữ bản cũ thêm 10 phút. Smoke test rớt thì xóa bản mới, traffic không đổi. Rollback chỉ chuyển traffic về bản trước. In ra bản nào đang chạy.

Viết thêm `docs/runbook.md`, mỗi việc là một lệnh copy được.

## 4. Phá lại

Lặp lại đúng ba lần deploy ở bước 2.

| | Trước | Sau |
|---|---|---|
| Request hỏng khi deploy bản tốt | | |
| Request hỏng khi deploy bản hỏng | | |
| Thời gian quay lại bản cũ | | |
| Bản hỏng mà `/health` vẫn xanh | | |

## Rút ra

**Giải thích được:** bản mới đã xóa một cột trong database thì `rollback.sh` có cứu được không?

<details>
<summary>Đáp án, xem sau khi đã tự trả lời</summary>

Không. Code cũ quay lại nhưng cột đã mất. Vì vậy thay đổi database phải theo kiểu thêm trước, xóa sau.

</details>

**Thứ nó thay thế:** sửa lỗi trong hoảng loạn.

## Đi xa hơn

- **Đưa lên mạng thật:** Cloud Run làm sẵn việc giữ bản cũ và chuyển traffic. Nhờ AI viết job deploy dùng `--no-traffic`, smoke test, rồi mới chuyển. Có thể phát sinh chi phí, nên đặt [cảnh báo ngân sách](https://docs.cloud.google.com/billing/docs/how-to/budgets) trước.
- **Terraform:** sửa tay một thông số trên web cloud, rồi chạy `terraform plan` để thấy nó tố cáo bạn.

## Hay kẹt

| Thấy | Thường là do |
|---|---|
| Smoke test lúc đạt lúc không | Gọi trước khi app nạp xong tài liệu. Cho thử lại vài lần |
| Chuyển traffic rồi vẫn thấy bản cũ | Caddy chưa nạp lại cấu hình |

---

[← Lý thuyết](1-theory.md) · [Ngày 3](README.md) · [Ngày 4 →](../day-04/README.md)
