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

## Thực hành trong project

**Nỗi đau: Bản mới hỏng và không có đường lui.** Tối thứ Sáu bạn đưa bản mới lên. Nó hỏng. Bản cũ đã bị ghi đè, và người dùng đang chờ trong lúc bạn sửa. Hôm nay bạn đếm xem mỗi phút lúng túng tốn bao nhiêu request.

[Làm bài này](2-practice.md) trong project [Trợ lý tài liệu database](../../projects/02-knowledge-assistant.md), khoảng 3 đến 4 giờ:

1. Làm theo cách dễ nhất.
2. Để nó hỏng và ghi lại con số.
3. Chữa, hiểu vì sao cách chữa có tác dụng.
4. Phá lại đúng kiểu cũ, so trước với sau.

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- `notes/pains.md` có số trước và sau của nỗi đau hôm nay.
- Trả lời được bằng lời của mình: *Container chết lúc 2 giờ sáng: 5 phút đầu bạn xem gì?*

## Tra cứu thêm

- [Cloud Run docs](https://cloud.google.com/run/docs) hoặc AWS EC2, nếu bạn muốn dùng lại repo DBMS

---

[← Ngày 2](../day-02/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 4 →](../day-04/README.md)
