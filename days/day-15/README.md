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

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- Trả lời được bằng lời của mình: *Sự cố nào bạn thấy trước cả alert? Vì sao?*

## Làm trên repo, không bắt buộc

Phần này chạy trên máy bạn. Để dành tới khi project cần. Cách làm từng bước: [thực hành](2-practice.md).

<details>
<summary>Danh sách việc</summary>

**Phần lõi**

- Chọn ngẫu nhiên 5 sự cố trong `labs/drills.md`. Xử lý chỉ bằng runbook, dashboard và trace.
- Viết postmortem cho sự cố nặng nhất.
- Chấm rubric và ghi 3 điểm yếu nhất cần luyện trong project.

**Phá và đo**

- **Phá:** Vẽ lại kiến trúc của cả hai lab trên giấy trắng, không nhìn tài liệu.
- **Đo**, ghi vào `docs/metrics.md`: Thời gian phát hiện và khắc phục từng sự cố, điểm rubric.

**Mở rộng**

- Trả lời 20 câu trong `docs/interview-questions.md` thành tiếng.
- Đọc `docs/templates/prr.md` và đánh dấu mục nào hai lab chưa đạt.

**Gate của phần này**

- Tìm được nguyên nhân một câu trả lời sai bằng trace. Injection bị chặn. Provider sập thì vẫn trả lời được. Rubric từ 10/16.

</details>

---

[← Ngày 14](../day-14/README.md) · [Roadmap](../../ROADMAP.md) · [Project 1 →](../../projects/01-ml-platform.md)
