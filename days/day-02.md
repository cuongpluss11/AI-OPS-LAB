# Ngày 2: Docker và CI

Phần 1: Nền tảng Ops

**Mục tiêu:** Mỗi commit được kiểm tra và đóng gói giống hệt nhau trên mọi máy.

## Học (tối đa 1 giờ)

Đọc nguồn đầu tiên, các nguồn còn lại để tra cứu.

- [Docker: build best practices](https://docs.docker.com/build/building/best-practices/)
- [DevOps Peach: Docker images](https://devopsforpeach.dev/#docker-images)
- [DevOps Peach: GitHub Actions](https://devopsforpeach.dev/#devops-cicd-github-actions)

## Thực hành: phần lõi

- [ ] Viết Dockerfile nhiều tầng, chạy bằng user thường, có healthcheck.
- [ ] Viết `compose.yaml` chạy API cùng Prometheus và Grafana.
- [ ] CI build image và đẩy lên GHCR với tag là commit SHA.

## Thực hành: phần mở rộng

- [ ] Quét image bằng Trivy trong CI.
- [ ] Thêm `pre-commit` chạy ruff.
- [ ] Bật branch protection: phải qua PR và CI xanh.

## Phá, đo, giải thích

- [ ] **Phá:** Đổi cổng trong image, tìm lỗi chỉ bằng `docker logs` và `docker inspect`. Sau đó làm hỏng một test và xem CI chặn PR.
- [ ] **Đo**, ghi vào `docs/metrics.md`: Kích thước image trước và sau khi tối ưu, thời gian chạy CI.
- [ ] **Giải thích** trong `notes/day-02.md`: Secret lọt vào một layer rồi bị xóa ở layer sau thì còn lộ không?

---

[← Ngày 1](day-01/README.md) · [Roadmap](../ROADMAP.md) · [Ngày 3 →](day-03.md)
