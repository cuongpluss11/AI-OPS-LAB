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

## Thực hành trong project

**Nỗi đau: Máy bạn chạy được, máy khác thì không.** Bạn gửi project cho một người bạn. Họ mất cả buổi vẫn chưa chạy được, trong khi máy bạn chạy ngon. Lỗi không nằm ở code, mà ở những thứ máy bạn có sẵn và không ai ghi lại.

[Làm bài này](2-practice.md) trong project [Trợ lý tài liệu database](../../projects/02-knowledge-assistant.md), khoảng 3 đến 4 giờ:

1. Làm theo cách dễ nhất.
2. Để nó hỏng và ghi lại con số.
3. Chữa, hiểu vì sao cách chữa có tác dụng.
4. Phá lại đúng kiểu cũ, so trước với sau.

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- `notes/pains.md` có số trước và sau của nỗi đau hôm nay.
- Trả lời được bằng lời của mình: *Secret lọt vào một layer rồi bị xóa ở layer sau thì còn lộ không?*

## Tra cứu thêm

- [Docker: build best practices](https://docs.docker.com/build/building/best-practices/)

---

[← Ngày 1](../day-01/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 3 →](../day-03/README.md)
