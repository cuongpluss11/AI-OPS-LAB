# Thực hành Ngày 15: Có đủ đồ nghề mà vẫn luống cuống khi có sự cố

Phần 3: LLMOps · Project: [Trợ lý tài liệu database](../../projects/02-knowledge-assistant.md) · Khoảng 4 đến 5 giờ, theo ước lượng · Làm sau [lý thuyết](1-theory.md) và [trắc nghiệm](README.md#trắc-nghiệm-và-thực-hành-trên-web)

**Nỗi đau:** Bạn đã có log, metric, trace, rollback, dự phòng. Nhưng lúc hỏng thật, bạn quên mất dashboard ở đâu và mở nhầm log. Hôm nay bạn tập cho tay quen, và tìm ra chỗ hệ thống còn hở.

Ghi mọi con số vào `notes/pains.md` của project, mỗi ngày một mục. Đây là chất liệu để đi phỏng vấn.

## 1. Chuẩn bị bẫy

Commit hết code. Chạy trợ lý với tải nhẹ trong suốt buổi. Rồi nhờ AI, trong một cuộc chat khác:

> Đọc project này. Viết 5 script `game-day/1.sh` đến `5.sh`, mỗi script gây một sự cố thuộc một nhóm khác nhau: deploy hỏng, tìm kiếm sai, nhà cung cấp LLM chậm, prompt tệ đi, agent lặp. Kèm `undo-1.sh` đến `undo-5.sh`. Chỉ tác động tới môi trường trên máy này, không xóa thứ gì không khôi phục được. Đừng cho tôi biết script nào gây sự cố gì.

Nhờ được một người bạn tự tay phá thì còn tốt hơn.

## 2. Để nó đau

Chạy từng script. Chỉ được dùng runbook, dashboard, trace và log, **không mở code**. Quá 30 phút thì dừng, ghi lại chỗ kẹt.

Ghi ngay trong lúc làm:

```text
Giờ gây sự cố:
Giờ phát hiện, nhờ gì:
Giả thuyết, và cách bác bỏ nó:
Giờ người dùng hết bị ảnh hưởng, nhờ hành động nào:
Nguyên nhân gốc:
Runbook thiếu gì:
```

## 3. Chữa

Lần này thứ cần chữa là **quy trình**. Sau mỗi sự cố, sửa runbook ngay. Xong cả năm, chọn sự cố dạy bạn nhiều nhất và viết postmortem theo [mẫu](../../docs/templates/postmortem.md). Rồi nhờ AI phản biện:

> Đây là postmortem của tôi. Chỉ ra câu nào đang đổ lỗi cho người, chỗ nào đoán mà viết như chắc chắn, và việc nào trong danh sách sẽ làm không ngăn được sự cố lặp lại. Đừng viết lại hộ tôi.

Làm luôn một việc trong danh sách đó.

## 4. Phá lại

Hôm sau, chạy lại hai sự cố bạn xử lý chậm nhất.

| Sự cố | Phát hiện: lần 1 / lần 2 | Khôi phục: lần 1 / lần 2 | Cảnh báo có kêu? |
|---|---|---|---|
| | | | |
| | | | |

## Rút ra

**Giải thích được:** sự cố nào bạn biết trước cả cảnh báo? Đó là chỗ hệ thống đang mù.

**Thứ nó thay thế:** lần đầu tập cũng là lần cháy thật.

## Gom lại thành câu chuyện để đi phỏng vấn

Mở `notes/pains.md`. Bạn có tới 15 nỗi đau, mỗi cái có số trước và sau. Chọn ba cái hay nhất, kể thành tiếng, mỗi cái 2 phút: chuyện gì xảy ra, vì sao, bạn làm gì, số đổi thế nào, lần sau làm khác ra sao.

Chấm lại [rubric](../../docs/rubric.md). Không có link bằng chứng thì không có điểm.

## Hay kẹt

| Thấy | Thường là do |
|---|---|
| Metric không hiện gì | Không có traffic trong lúc phá |
| Biết ngay đáp án | Bạn đã đọc script. Nhờ người khác phá |

---

[← Lý thuyết](1-theory.md) · [Ngày 15](README.md) · [Tám mốc của project →](../../ROADMAP.md#tám-mốc-của-project)
