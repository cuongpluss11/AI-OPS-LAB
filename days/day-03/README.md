# Ngày 3: Deploy, rollback, Terraform

Phần 1: Nền tảng Ops · Tick tiến độ ở [issue #3](https://github.com/cuongpluss11/AI-OPS-LAB/issues/3)

**Mục tiêu:** Merge là lên mạng, hỏng là quay lại được.

## Đọc và làm theo thứ tự

| | File | Nội dung |
|---|---|---|
| 1 | [Lý thuyết](1-theory.md) | Hiểu bản chất, tính tay ví dụ, tự kiểm tra |
| 2 | [Thực hành](2-practice.md) | Từng bước: yêu cầu giao cho AI, cách kiểm tra, điều phải giải thích được |

## Phần lõi

- Deploy ra URL công khai, sau đó chạy smoke test.
- Tự deploy khi merge vào `main`.
- Viết `make rollback TAG=...` và một runbook ngắn.

## Phá, đo, giải thích

- **Phá:** Deploy một image thiếu biến môi trường, rollback, rồi viết postmortem 10 dòng.
- **Đo**, ghi vào `docs/metrics.md`: Thời gian từ lúc merge tới lúc chạy thật, thời gian rollback.
- **Giải thích** trong `notes/day-03.md`: Container chết lúc 2 giờ sáng: 5 phút đầu bạn xem gì?

## Phần mở rộng

- Mô tả service bằng Terraform, chạy đủ `plan`, `apply`, `destroy`.
- Ước tính chi phí mỗi tháng.
- Viết ADR chọn nền tảng deploy.

## Gate của phần này

- Đẩy một thay đổi lên `main` thì service tự cập nhật. Quay lại bản cũ được trong 5 phút.

## Tra cứu thêm

- [Cloud Run docs](https://cloud.google.com/run/docs) hoặc AWS EC2, nếu bạn muốn dùng lại repo DBMS
- [DevOps Peach: Release và giảm việc tay](https://devopsforpeach.dev/#sre-release-toil)
- [DevOps Peach: Terraform basics](https://devopsforpeach.dev/#terraform-basics)

---

[← Ngày 2](../day-02/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 4 →](../day-04/README.md)
