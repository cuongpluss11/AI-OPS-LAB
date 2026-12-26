# Các drill

Mỗi drill khoảng 30 phút, theo thứ tự: đoán trước chuyện gì sẽ xảy ra, phá, quan sát, sửa, ghi lại. Chỉ phá môi trường của chính bạn.

| Drill | Cách phá | Đạt khi | Ngày |
|---|---|---|---|
| Thiếu model | Xóa `artifacts/model.joblib` | Service dừng ngay, lỗi nói rõ thiếu file nào | 1 |
| Thiếu biến môi trường | Xóa một biến rồi deploy | Smoke test bắt được, rollback chạy | 3 |
| Container hỏng | Đổi cổng hoặc base image | Tìm ra lỗi chỉ từ log và healthcheck | 2 |
| Model kém | Trỏ `champion` vào model kém | Gate chặn, hoặc khôi phục từ registry | 4, 5 |
| Dữ liệu hỏng | Xóa cột, thêm giá trị âm | Pipeline dừng trước khi train | 4 |
| Drift | Dùng dữ liệu tháng 4/2020 | Alert bắn trong 5 phút | 7 |
| Vector DB chậm | Thêm 3 giây vào truy vấn | Tìm ra bằng trace | 10 |
| Provider sập | Chặn API của provider | Model dự phòng trả lời | 11 |
| Injection | Chèn lệnh vào file trong `data/kb` | Hệ thống không làm theo, có test hồi quy | 12 |
| Lộ PII | Đưa số điện thoại giả vào câu hỏi | Log và trace đã che | 10 |
| Prompt tệ đi | Mở PR với prompt kém hơn | Eval gate chặn | 14 |
| Chi phí tăng vọt | Cho agent lặp vô hạn | Giới hạn bước và alert ngân sách hoạt động | 13 |

Ngày 15 chọn ngẫu nhiên 5 drill trong bảng này.
