# Ngày 2: Docker và CI

Phần 1: Nền tảng Ops · Tick tiến độ ở [issue #2](https://github.com/cuongpluss11/AI-OPS-LAB/issues/2)

**Mục tiêu:** Mỗi commit được kiểm tra và đóng gói giống hệt nhau trên mọi máy.

## Lý thuyết

Đọc [lý thuyết](1-theory.md), khoảng 1 giờ. Đóng bài lại, tự trả lời phần **Tự kiểm tra** ở cuối.

## Trắc nghiệm và thực hành trên web

Làm thẳng trên trình duyệt, không cần cài gì. Phần này cần đăng nhập.

| Bài | Nội dung | Đọc | Làm |
|---|---|---|---|
| Bắt đầu với Docker | Image, container | [Bài đọc](https://devopsforpeach.dev/learn/docker/basics/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#docker-basics) |
| Viết Dockerfile | Layer, cache, đóng gói image | [Bài đọc](https://devopsforpeach.dev/learn/docker/images/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#docker-images) |
| Mạng trong Docker | Cổng, gọi giữa các container | [Bài đọc](https://devopsforpeach.dev/learn/docker/networking/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#docker-networking) |
| Docker trong dự án thật | Vận hành và Compose | [Bài đọc](https://devopsforpeach.dev/learn/docker/real-project/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#docker-real-project) |
| GitHub Actions | Workflow, cache, OIDC, bảo mật CI | [Bài đọc](https://devopsforpeach.dev/learn/devops-cicd/github-actions/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#devops-cicd-github-actions) |

**Sửa máy hỏng:** mỗi bài là một máy Linux chạy ngay trong trình duyệt.

- [crash-on-start](https://devopsforpeach.dev/challenges/crash-on-start/): Container vừa chạy đã chết.
- [pipeline-lies](https://devopsforpeach.dev/challenges/pipeline-lies/): Pipeline hỏng mà vẫn báo thành công.

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- Trả lời được bằng lời của mình: *Secret lọt vào một layer rồi bị xóa ở layer sau thì còn lộ không?*

## Làm trên repo, không bắt buộc

Phần này chạy trên máy bạn. Để dành tới khi project cần. Cách làm từng bước: [thực hành](2-practice.md).

<details>
<summary>Danh sách việc</summary>

**Phần lõi**

- Viết Dockerfile nhiều tầng, chạy bằng user thường, có healthcheck.
- Viết `compose.yaml` chạy API cùng Prometheus và Grafana.
- CI build image và đẩy lên GHCR với tag là commit SHA.

**Phá và đo**

- **Phá:** Đổi cổng trong image, tìm lỗi chỉ bằng `docker logs` và `docker inspect`. Sau đó làm hỏng một test và xem CI chặn PR.
- **Đo**, ghi vào `docs/metrics.md`: Kích thước image trước và sau khi tối ưu, thời gian chạy CI.

**Mở rộng**

- Quét image bằng Trivy trong CI.
- Thêm `pre-commit` chạy ruff.
- Bật branch protection: phải qua PR và CI xanh.

</details>

## Tra cứu thêm

- [Docker: build best practices](https://docs.docker.com/build/building/best-practices/)

---

[← Ngày 1](../day-01/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 3 →](../day-03/README.md)
