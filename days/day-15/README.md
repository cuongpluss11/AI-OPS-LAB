# Ngày 15: Game day và tổng ôn

Phần 3: LLMOps · Tick tiến độ ở [issue #15](https://github.com/cuongpluss11/AI-OPS-LAB/issues/15)

**Mục tiêu:** Chứng minh bạn vận hành được trước khi bắt tay vào project.

## Đọc và làm theo thứ tự

| | File | Nội dung |
|---|---|---|
| 1 | [Lý thuyết](1-theory.md) | Hiểu bản chất, tính tay ví dụ, tự kiểm tra |
| 2 | [Thực hành](2-practice.md) | Từng bước: yêu cầu giao cho AI, cách kiểm tra, điều phải giải thích được |

## Phần lõi

- Chọn ngẫu nhiên 5 sự cố trong `labs/drills.md`. Xử lý chỉ bằng runbook, dashboard và trace.
- Viết postmortem cho sự cố nặng nhất.
- Chấm rubric và ghi 3 điểm yếu nhất cần luyện trong project.

## Phá, đo, giải thích

- **Phá:** Vẽ lại kiến trúc của cả hai lab trên giấy trắng, không nhìn tài liệu.
- **Đo**, ghi vào `docs/metrics.md`: Thời gian phát hiện và khắc phục từng sự cố, điểm rubric.
- **Giải thích** trong `notes/day-15.md`: Sự cố nào bạn thấy trước cả alert? Vì sao?

## Phần mở rộng

- Trả lời 20 câu trong `docs/interview-questions.md` thành tiếng.
- Đọc `docs/templates/prr.md` và đánh dấu mục nào hai lab chưa đạt.

## Gate của phần này

- Tìm được nguyên nhân một câu trả lời sai bằng trace. Injection bị chặn. Provider sập thì vẫn trả lời được. Rubric từ 10/16.

## Tra cứu thêm

- [DevOps Peach: Quản lý sự cố](https://devopsforpeach.dev/#sre-incident-management)

---

[← Ngày 14](../day-14/README.md) · [Roadmap](../../ROADMAP.md) · [Project 1 →](../../projects/01-ml-platform.md)
