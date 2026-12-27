# Thực hành Ngày 7: Giám sát, drift, train lại

Phần 2: MLOps · Đọc [lý thuyết](1-theory.md) trước · Cách làm việc với AI: xem [ROADMAP](../../ROADMAP.md#học-với-ai-mà-vẫn-hiểu-bản-chất)

| Bước | Việc | Phần | Thời gian ước lượng |
| --- | --- | --- | --- |
| [1](#bước-1-dashboard-hệ-thống) | Dashboard hệ thống | Lõi | 45 phút |
| [2](#bước-2-tính-drift) | Tính drift | Lõi | 60 phút |
| [3](#bước-3-cảnh-báo-và-train-lại) | Cảnh báo và train lại | Lõi | 75 phút |
| [4](#bước-4-phá) | Phá bằng tháng 4/2020 | Lõi | 40 phút |
| [5](#bước-5-mở-rộng) | Sai số thật, runbook, rubric | Mở rộng | 75 phút |

## Bước 1: Dashboard hệ thống

Tự tay tạo trong Grafana, chưa cần AI. Bốn ô: traffic, tỷ lệ lỗi, p95, bộ nhớ của tiến trình (`process_resident_memory_bytes`). Vẽ đường SLO của Ngày 6 lên ô p95.

Xong thì xuất JSON và nhờ AI chuyển thành cấu hình tự nạp trong `compose.yaml`, để xóa container đi dựng lại vẫn còn dashboard.

**Kiểm tra:** che tiêu đề các ô lại. Người khác nhìn vào có biết hệ thống đang khỏe hay ốm trong 10 giây không?

## Bước 2: Tính drift

**Tự làm trước:** tính PSI cho `lag_24h` bằng 10 cột trong notebook, theo công thức ở bài lý thuyết. Kết quả tháng 4 phải lớn hơn 1. Chia cột theo **dữ liệu train** rồi áp nguyên các cột đó cho dữ liệu mới. Chia lại cho từng bên thì không so được.

**Giao cho AI:**

> Viết `demand/drift.py`: so feature của một tháng với tập train bằng Evidently, lưu báo cáo HTML, và xuất PSI của từng feature thành metric Prometheus qua Pushgateway. Kèm metric ghi thời điểm chạy thành công gần nhất. Giữ đúng 30 khu vực lúc train, không chọn lại 30 khu vực đông nhất của tháng mới.

**Phải giải thích được:** câu cuối cùng ngăn sai lầm gì?

<details>
<summary>Đáp án</summary>

`hourly_demand` tự chọn 30 khu vực đông nhất của dữ liệu đưa vào. Tháng 4 có thể ra danh sách khác, khi đó ta đang so hai nhóm khu vực khác nhau và gọi nó là drift.

</details>

Mở báo cáo HTML và đọc từng biểu đồ. Đối chiếu PSI của Evidently với số bạn tự tính. Lệch thì tìm xem hai bên chia cột khác nhau thế nào.

## Bước 3: Cảnh báo và train lại

**Giao cho AI:**

> Thêm Pushgateway và Alertmanager vào `compose.yaml`. Luật cảnh báo: PSI của `lag_24h` hoặc `lag_168h` trên 0,25; tỷ lệ lỗi vượt SLO; job drift không chạy thành công trong 26 giờ. Mỗi cảnh báo có `summary` và link tới mục trong `docs/runbooks/demand.md`. Alertmanager gọi webhook tới một service nhỏ, service này khởi động flow train lại của Ngày 5. Webhook cần token. Nhận hai cảnh báo giống nhau trong một giờ thì chỉ train một lần.

**Phải giải thích được:** vì sao train lại vẫn phải đi qua gate, dù cảnh báo là thật?

## Bước 4: Phá

1. Chạy job drift với tháng 2 trước. Không được có cảnh báo. Nếu có, ngưỡng đang quá nhạy.
2. Chạy với tháng 4/2020. **Đoán trước:** PSI của từng feature là bao nhiêu, cảnh báo nào bắn?
3. Bấm giờ: từ lúc chạy job tới lúc cảnh báo bắn, tới lúc train xong, tới lúc có quyết định đổi model.
4. Tính MAE của model cũ và baseline trên tháng 4. So với bảng trong bài lý thuyết: khoảng 1,52 và 0,78.
5. Cho webhook train bằng nhãn xáo trộn. Gate phải chặn, `champion` giữ nguyên.
6. Dừng job drift. Cảnh báo "job không chạy" có bắn không? Tạm hạ 26 giờ xuống vài phút để thử.

## Bước 5: Mở rộng

- **Sai số thật:** lưu mỗi dự đoán kèm thời điểm được dự đoán. Khi có số chuyến thật thì ghép vào, tính MAE, MAE của baseline và sai số tương đối theo ngày. Đặt cảnh báo khi model thua baseline ba ngày liền.
- **Runbook:** mỗi cảnh báo một mục: dấu hiệu, kiểm tra gì, làm gì, khi nào gọi người khác.
- **Rubric:** chấm `docs/rubric.md` cột Ngày 7. Chỉ cho điểm khi có link bằng chứng.

## Ghi lại

Trong `docs/metrics.md`: thời gian từ lúc drift tới lúc cảnh báo, điểm rubric. Trong `notes/day-07.md`: chưa có nhãn thật thì giám sát chất lượng model bằng gì, và cách đó có thể sai thế nào?

## Hết Phần 2

Đóng hết tài liệu, vẽ lại toàn bộ đường đi từ dữ liệu thô tới lúc model được thay. Chỗ nào vẽ không ra thì đọc lại ngày đó.

## Lỗi hay gặp

| Thấy | Nguyên nhân thường gặp |
| --- | --- |
| Luật ở trạng thái `Pending` mãi | Chưa đủ thời gian trong `for`, hoặc số liệu chập chờn |
| Số ở Pushgateway không đổi | Pushgateway giữ giá trị cuối cùng mãi mãi. Vì vậy mới cần metric thời điểm chạy |
| Alertmanager không gọi webhook | Dùng `localhost` thay cho tên service |
| Drift báo liên tục mỗi tuần | So với cả tập train mà quên tính mùa vụ, hoặc mẫu quá ít |

---

[← Lý thuyết](1-theory.md) · [Ngày 7](README.md) · [Ngày 8 →](../day-08/README.md)
