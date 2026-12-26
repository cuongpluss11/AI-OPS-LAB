# Ngày 3: Deploy, rollback, Terraform

Phần 1: Nền tảng Ops

**Mục tiêu:** Merge là lên mạng, hỏng là quay lại được.

## Học (tối đa 1 giờ)

Đọc nguồn đầu tiên, các nguồn còn lại để tra cứu.

- [Cloud Run docs](https://cloud.google.com/run/docs) hoặc AWS EC2, nếu bạn muốn dùng lại repo DBMS
- [DevOps Peach: Release và giảm việc tay](https://devopsforpeach.dev/#sre-release-toil)
- [DevOps Peach: Terraform basics](https://devopsforpeach.dev/#terraform-basics)

## Thực hành: phần lõi

- [ ] Deploy ra URL công khai, sau đó chạy smoke test.
- [ ] Tự deploy khi merge vào `main`.
- [ ] Viết `make rollback TAG=...` và một runbook ngắn.

## Thực hành: phần mở rộng

- [ ] Mô tả service bằng Terraform, chạy đủ `plan`, `apply`, `destroy`.
- [ ] Ước tính chi phí mỗi tháng.
- [ ] Viết ADR chọn nền tảng deploy.

## Phá, đo, giải thích

- [ ] **Phá:** Deploy một image thiếu biến môi trường, rollback, rồi viết postmortem 10 dòng.
- [ ] **Đo**, ghi vào `docs/metrics.md`: Thời gian từ lúc merge tới lúc chạy thật, thời gian rollback.
- [ ] **Giải thích** trong `notes/day-03.md`: Container chết lúc 2 giờ sáng: 5 phút đầu bạn xem gì?

## Gate của phần này

- [ ] Đẩy một thay đổi lên `main` thì service tự cập nhật. Quay lại bản cũ được trong 5 phút.

---

[← Ngày 2](day-02.md) · [Roadmap](../ROADMAP.md) · [Ngày 4 →](day-04.md)
