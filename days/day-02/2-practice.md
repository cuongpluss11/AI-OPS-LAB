# Thực hành Ngày 2: Máy bạn chạy được, máy khác thì không

Phần 1: Nền tảng Ops · Project: [Trợ lý tài liệu database](../../projects/02-knowledge-assistant.md) · Khoảng 3 đến 4 giờ, theo ước lượng · Làm sau [lý thuyết](1-theory.md) và [trắc nghiệm](README.md#trắc-nghiệm-và-thực-hành-trên-web)

**Nỗi đau:** Bạn gửi project cho một người bạn. Họ mất cả buổi vẫn chưa chạy được, trong khi máy bạn chạy ngon. Lỗi không nằm ở code, mà ở những thứ máy bạn có sẵn và không ai ghi lại.

Ghi mọi con số vào `notes/pains.md` của project, mỗi ngày một mục. Đây là chất liệu để đi phỏng vấn.

## 1. Làm cách dễ nhất

Cài [Docker Desktop](https://docs.docker.com/desktop/setup/install/windows-install/) và bật tích hợp với Ubuntu trong phần WSL. Đẩy project lên một repo GitHub riêng, rồi giả làm người bạn kia trong một máy trống:

```bash
docker run -it --rm python:3.12-slim bash
```

Trong đó, cài git, tải repo về và làm theo đúng `README.md` cho tới khi `search` ra kết quả.

## 2. Để nó đau

Ghi lại từng bước phải làm mà README không nói. Rồi thử cách đóng gói ngây thơ:

> Viết Dockerfile đơn giản nhất: base `python:3.12`, copy cả folder, cài thư viện, chạy API.

1. Build trên máy bạn: chạy được. Build từ **bản mới tải về từ GitHub**: đoán trước xem có chạy không.
2. Sửa một chữ trong `api.py` rồi build lại. Mất bao lâu, dù chỉ đổi một chữ?
3. Xem kích thước bằng `docker images`.

<details>
<summary>Đáp án, xem sau khi đã tự trả lời</summary>

Bản build từ GitHub thiếu `data/raw`, vì folder này nằm trong `.gitignore`. Trên máy bạn thì nó có sẵn nên được copy vào image. API sẽ báo thiếu tài liệu. Đây chính là "máy tôi chạy được" ở dạng khó thấy nhất.

</details>

## 3. Chữa

**Giao cho AI:**

> Viết lại Dockerfile nhiều tầng, base `python:3.12-slim`. Cài thư viện từ `uv.lock` trước, copy code sau. Có một tầng tải tài liệu bằng `dbdocs fetch`. Chạy bằng user thường, nghe `0.0.0.0`, cổng lấy từ biến `PORT`. Có healthcheck và `.dockerignore`. Rồi viết CI trên GitHub Actions: lint, test, `dbdocs eval`, build image; trên `main` thì đẩy lên GHCR với tag là commit SHA. Ghim action bên thứ ba bằng SHA.

## 4. Phá lại

Làm lại ba việc ở bước 2 với image mới. Sau đó mở một PR có test sai để xem CI chặn.

| | Trước | Sau |
|---|---|---|
| Số bước để người khác chạy được | | |
| Build từ bản tải trên GitHub | | |
| Thời gian build lại khi sửa một chữ | | |
| Kích thước image | | |

## Rút ra

**Giải thích được:** từng dòng Dockerfile. Dòng nào không biết bỏ đi thì hỏng gì, hãy bỏ thử.

**Thứ nó thay thế:** một trang hướng dẫn cài đặt luôn bị cũ.

## Đi xa hơn

- Ghi một key giả vào image ở một lớp, xóa ở lớp sau, rồi dùng `docker save` để tìm lại nó.
- Thêm Prometheus và Grafana bằng Compose, vẽ tỷ lệ lỗi và p95 của Ngày 1.

## Hay kẹt

| Thấy | Thường là do |
|---|---|
| Container chạy nhưng không vào được | App nghe `127.0.0.1` thay vì `0.0.0.0` |
| CI báo `denied` khi đẩy image | Job thiếu quyền `packages: write` |

---

[← Lý thuyết](1-theory.md) · [Ngày 2](README.md) · [Ngày 3 →](../day-03/README.md)
