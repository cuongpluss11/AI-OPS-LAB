# Ngày 15: Game day và tổng ôn

Phần 3: LLMOps · Tick tiến độ ở [issue #15](https://github.com/cuongpluss11/AI-OPS-LAB/issues/15)

**Mục tiêu:** Chứng minh bạn vận hành được trước khi bắt tay vào project.

## Lý thuyết

Đọc [lý thuyết](1-theory.md), khoảng 1 giờ. Đóng bài lại, tự trả lời phần **Tự kiểm tra** ở cuối.

## Trắc nghiệm và thực hành trên web

Làm thẳng trên trình duyệt, không cần cài gì. Phần này cần đăng nhập.

| Bài | Nội dung | Đọc | Làm |
|---|---|---|---|
| Quản lý sự cố | Vai trò, mức độ, postmortem | [Bài đọc](https://devopsforpeach.dev/learn/sre/incident-management/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#sre-incident-management) |

**Sửa máy hỏng:** mỗi bài là một máy Linux chạy ngay trong trình duyệt.

- [uninvited-guest](https://devopsforpeach.dev/challenges/uninvited-guest/): Lần theo log một vụ xâm nhập.
- [no-space-left](https://devopsforpeach.dev/challenges/no-space-left/): Xóa file lớn mà ổ đĩa vẫn đầy.
- [restore-point](https://devopsforpeach.dev/challenges/restore-point/): Khôi phục đúng một file từ bản sao lưu.
- [rotten-rotation](https://devopsforpeach.dev/challenges/rotten-rotation/): Script xoay log làm sai mà vẫn báo thành công.

## Thực hành trong project

**Nỗi đau: Có đủ đồ nghề mà vẫn luống cuống khi có sự cố.** Bạn đã có log, metric, trace, rollback, dự phòng. Nhưng lúc hỏng thật, bạn quên mất dashboard ở đâu và mở nhầm log. Hôm nay bạn tập cho tay quen, và tìm ra chỗ hệ thống còn hở.

[Làm bài này](2-practice.md) trong project [Trợ lý tài liệu database](../../projects/02-knowledge-assistant.md), khoảng 4 đến 5 giờ:

1. Làm theo cách dễ nhất.
2. Để nó hỏng và ghi lại con số.
3. Chữa, hiểu vì sao cách chữa có tác dụng.
4. Phá lại đúng kiểu cũ, so trước với sau.

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- `notes/pains.md` có số trước và sau của nỗi đau hôm nay.
- Trả lời được bằng lời của mình: *Sự cố nào bạn thấy trước cả alert? Vì sao?*

---

[← Ngày 14](../day-14/README.md) · [Roadmap](../../ROADMAP.md) · [Project 1 →](../../projects/01-ml-platform.md)
