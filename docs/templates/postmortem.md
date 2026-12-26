# Postmortem: Drift không được phát hiện trong 3 ngày

- **Ngày sự cố:** ...
- **Thời gian phát hiện:** ...
- **Thời gian khắc phục:** ...
- **Mức độ:** SEV-2
- **Người viết:** ...

## Tóm tắt
Model churn dự đoán sai nhiều hơn bình thường do thay đổi chính sách giá.
Alert drift không bắn vì ngưỡng đặt quá cao và chỉ chạy 1 lần/ngày.

## Ảnh hưởng
- 12% prediction bị sai trong 3 ngày.
- Không có user bị ảnh hưởng trực tiếp (batch job).
- Không mất dữ liệu.

## Dòng thời gian
- 01/12 08:00 — deploy model v1.4.
- 02/12 10:00 — data distribution thay đổi.
- 05/12 09:00 — alert bắn.
- 05/12 09:30 — xác nhận drift.
- 05/12 11:00 — retrain + canary.
- 05/12 14:00 — promote v1.5.

## Root cause
1. Ngưỡng drift dùng PSI > 0.3, trong khi dữ liệu thực tế thay đổi âm thầm (PSI 0.18).
2. Job drift chạy 1 lần/ngày, không theo giờ.
3. Không có alert trên prediction distribution.

## Điều gì tốt
- Rollback nhanh.
- Có runbook.
- Eval gate chặn model kém.

## Điều gì chưa tốt
- Ngưỡng drift không được review định kỳ.
- Thiếu monitor trên input schema.
- Chưa có chủ sở hữu cho alert drift.

## Hành động
| Hành động | Owner | Deadline | Trạng thái |
|---|---|---|---|
| Hạ ngưỡng PSI xuống 0.15 | ... | 07/12 | Done |
| Chạy drift mỗi 2h | ... | 08/12 | Done |
| Thêm alert prediction distribution | ... | 10/12 | In progress |
| Thêm test schema | ... | 12/12 | Todo |

## Bài học
- Alert phải được test bằng dữ liệu giả lập.
- Ngưỡng là quyết định sản phẩm, không phải hằng số.
