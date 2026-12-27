# Thực hành Ngày 15: Game day và tổng ôn

Phần 3: LLMOps · Đọc [lý thuyết](1-theory.md) trước · Cách làm việc với AI: xem [ROADMAP](../../ROADMAP.md#học-với-ai-mà-vẫn-hiểu-bản-chất)

| Bước | Việc | Phần | Thời gian ước lượng |
| --- | --- | --- | --- |
| [1](#bước-1-chuẩn-bị) | Chuẩn bị | Lõi | 30 phút |
| [2](#bước-2-năm-sự-cố) | Năm sự cố | Lõi | 2,5 giờ |
| [3](#bước-3-postmortem) | Postmortem | Lõi | 45 phút |
| [4](#bước-4-chấm-rubric) | Chấm rubric | Lõi | 30 phút |
| [5](#bước-5-mở-rộng) | Vẽ lại kiến trúc, phỏng vấn thử, PRR | Mở rộng | 2 giờ |

## Bước 1: Chuẩn bị

1. Dựng cả hai lab, kiểm tra dashboard và trace có số liệu. Commit hết code trước khi phá.
2. Đọc lại runbook lần cuối. Trong lúc diễn tập chỉ được dùng **runbook, dashboard, trace và log**, không mở code.
3. Viết luật dừng: quá 30 phút chưa ra thì dừng, ghi lại chỗ kẹt, xem đáp án. Kẹt cũng là kết quả.

**Chọn sự cố.** Tự chọn thì bạn biết trước đáp án. Có hai cách tốt hơn:

- Nhờ một người bạn chọn 5 dòng trong `labs/drills.md` và tự tay phá.
- Nhờ AI:

> Chọn ngẫu nhiên 5 sự cố trong `labs/drills.md`, mỗi sự cố thuộc một ngày khác nhau. Viết 5 script `game-day/1.sh` đến `5.sh` gây sự cố và `undo-1.sh` đến `undo-5.sh` để hoàn tác. Chỉ tác động tới lab chạy trên máy này, không đụng tới cloud, không xóa dữ liệu không khôi phục được. Đừng nói cho tôi biết script nào gây sự cố gì.

Chạy tải nhẹ trong suốt buổi. Không có traffic thì metric không có gì để hiện.

## Bước 2: Năm sự cố

Với mỗi sự cố, ghi **ngay lúc đó**:

```text
Sự cố số:
Giờ gây:
Giờ phát hiện, và nhờ gì (cảnh báo, dashboard, hay tình cờ):
Giả thuyết 1, cách bác bỏ, kết quả:
Giả thuyết 2, cách bác bỏ, kết quả:
Giờ hết ảnh hưởng, nhờ hành động nào:
Nguyên nhân gốc:
Runbook thiếu gì:
```

Sửa runbook **ngay sau mỗi sự cố**, đừng để dồn cuối ngày.

Kết thúc bằng bảng:

| Sự cố | Phát hiện sau | Khôi phục sau | Cảnh báo có bắn? | Runbook đủ? |
| --- | --- | --- | --- | --- |
| 1 | | | | |

## Bước 3: Postmortem

Chọn sự cố **dạy bạn nhiều nhất**, không nhất thiết là cái lâu nhất. Viết theo `docs/templates/postmortem.md`, lưu vào `docs/postmortems/`.

Viết xong thì nhờ AI phản biện:

> Đây là postmortem của tôi. Chỉ ra câu nào đang đổ lỗi cho người, chỗ nào suy đoán mà viết như chắc chắn, và việc sẽ làm nào không ngăn được sự cố này lặp lại. Đừng viết lại hộ tôi.

Làm luôn **một** việc trong danh sách sẽ làm.

## Bước 4: Chấm rubric

Điền cột Ngày 15 trong `docs/rubric.md`. Luật: **không có link thì không có điểm**. So với cột Ngày 7, rồi ghi ba điểm yếu nhất và project nào sẽ luyện từng điểm.

**Gate của Phần 3**, tự kiểm tra bằng cách làm lại chứ không nhớ lại:

- [ ] Mở trace, chỉ ra nguyên nhân một câu trả lời sai.
- [ ] Tài liệu độc của Ngày 12 vẫn bị chặn.
- [ ] Cắt nhà cung cấp chính, `/ask` vẫn trả lời.
- [ ] Rubric từ 10/16.

Chưa đạt thì quay lại đúng ngày đó. Bắt đầu project khi nền còn hổng sẽ tốn thời gian hơn.

## Bước 5: Mở rộng

- **Vẽ lại kiến trúc:** giấy trắng, không tài liệu, cả hai lab. Rồi so với code. Chỗ vẽ sai là chỗ chưa hiểu.
- **Phỏng vấn thử:** trả lời thành tiếng 20 câu trong `docs/interview-questions.md`, mỗi câu 2 phút, có ghi âm. Mỗi câu phải có **một con số hoặc một sự cố của chính bạn**. Có thể nhờ AI đóng vai người phỏng vấn và hỏi xoáy.
- **PRR:** đọc `docs/templates/prr.md`, đánh dấu mục hai lab chưa đạt. Danh sách đó là đầu vào cho Project 1.

## Ghi lại

Trong `docs/metrics.md`: thời gian phát hiện và khôi phục từng sự cố, điểm rubric. Trong `notes/day-15.md`: sự cố nào bạn thấy trước cả cảnh báo, vì sao?

## Sau hôm nay

Mở [Project 1](../../projects/01-ml-platform.md). Lần này không có hướng dẫn từng bước, và đó là chủ ý.

---

[← Lý thuyết](1-theory.md) · [Ngày 15](README.md) · [Project 1 →](../../projects/01-ml-platform.md)
