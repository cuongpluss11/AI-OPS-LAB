# Ngày 3: Deploy, rollback, Terraform

Phần 1: Nền tảng Ops · Tick tiến độ ở [issue #3](https://github.com/cuongpluss11/AI-OPS-LAB/issues/3)

**Mục tiêu:** Merge là lên mạng, hỏng là quay lại được.

## Lý thuyết

Đọc [lý thuyết](1-theory.md), khoảng 1 giờ. Đóng bài lại, tự trả lời phần **Tự kiểm tra** ở cuối.

## Trắc nghiệm và thực hành trên web

Làm thẳng trên trình duyệt, không cần cài gì. Phần này cần đăng nhập.

| Bài | Nội dung | Đọc | Làm |
|---|---|---|---|
| Phát hành an toàn | Canary, tắt khẩn cấp, tự rollback | [Bài đọc](https://devopsforpeach.dev/learn/sre/release-toil/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#sre-release-toil) |
| Terraform cơ bản | Plan, apply, state | [Bài đọc](https://devopsforpeach.dev/learn/terraform/basics/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#terraform-basics) |
| Môi trường, import và drift | Thực tế lệch với file | [Bài đọc](https://devopsforpeach.dev/learn/terraform/environments-drift/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#terraform-environments-drift) |

**Sửa máy hỏng:** mỗi bài là một máy Linux chạy ngay trong trình duyệt.

- [fast-rollback](https://devopsforpeach.dev/challenges/fast-rollback/): Rollback bản lỗi, rồi làm cho deploy an toàn.
- [friday-deploy](https://devopsforpeach.dev/challenges/friday-deploy/): Service chết sau một lần deploy.
- [hotfix-drift](https://devopsforpeach.dev/challenges/hotfix-drift/): Có người sửa tay trên máy chủ.

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- Trả lời được bằng lời của mình: *Container chết lúc 2 giờ sáng: 5 phút đầu bạn xem gì?*

## Làm trên repo, không bắt buộc

Phần này chạy trên máy bạn. Để dành tới khi project cần. Cách làm từng bước: [thực hành](2-practice.md).

<details>
<summary>Danh sách việc</summary>

**Phần lõi**

- Deploy ra URL công khai, sau đó chạy smoke test.
- Tự deploy khi merge vào `main`.
- Viết `make rollback TAG=...` và một runbook ngắn.

**Phá và đo**

- **Phá:** Deploy một image thiếu biến môi trường, rollback, rồi viết postmortem 10 dòng.
- **Đo**, ghi vào `docs/metrics.md`: Thời gian từ lúc merge tới lúc chạy thật, thời gian rollback.

**Mở rộng**

- Mô tả service bằng Terraform, chạy đủ `plan`, `apply`, `destroy`.
- Ước tính chi phí mỗi tháng.
- Viết ADR chọn nền tảng deploy.

**Gate của phần này**

- Đẩy một thay đổi lên `main` thì service tự cập nhật. Quay lại bản cũ được trong 5 phút.

</details>

## Tra cứu thêm

- [Cloud Run docs](https://cloud.google.com/run/docs) hoặc AWS EC2, nếu bạn muốn dùng lại repo DBMS

---

[← Ngày 2](../day-02/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 4 →](../day-04/README.md)
