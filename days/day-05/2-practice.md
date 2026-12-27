# Thực hành Ngày 5: Pipeline và gate cho model

Phần 2: MLOps · Đọc [lý thuyết](1-theory.md) trước · Cách làm việc với AI: xem [ROADMAP](../../ROADMAP.md#học-với-ai-mà-vẫn-hiểu-bản-chất)

| Bước | Việc | Phần | Thời gian ước lượng |
| --- | --- | --- | --- |
| [1](#bước-1-viết-flow) | Viết flow | Lõi | 75 phút |
| [2](#bước-2-retry-và-lịch-chạy) | Retry và lịch chạy | Lõi | 30 phút |
| [3](#bước-3-gate) | Gate champion và challenger | Lõi | 60 phút |
| [4](#bước-4-phá) | Phá | Lõi | 40 phút |
| [5](#bước-5-mở-rộng) | Batch dự đoán, ADR | Mở rộng | 75 phút |

## Bước 1: Viết flow

Trước khi nhờ AI, **tự vẽ DAG ra giấy**: mỗi bước nhận gì, trả gì, hỏng thì sao.

**Giao cho AI:**

> Viết `demand/pipeline.py` bằng Prefect 3. Các task: tải, kiểm tra schema, tạo feature, train, đánh giá, gate, đăng ký. Dùng lại hàm có sẵn trong `demand`, không copy logic. Flow nhận danh sách tháng và ghi mọi thứ vào MLflow. Thêm lệnh `make pipeline MONTHS="2020-01 2020-02"`.

**Kiểm tra:** chạy `uv run prefect server start` ở một terminal, chạy pipeline ở terminal khác, rồi mở http://localhost:4200 xem từng bước tốn bao lâu. MAE phải khớp với `make train`.

**Phải giải thích được:** bước nào lâu nhất? Nếu bước đánh giá lỗi thì có phải tải lại không?

## Bước 2: Retry và lịch chạy

**Giao cho AI:**

> Thêm retry chỉ cho task tải: tối đa 3 lần, chờ tăng dần, có jitter. Không retry khi gặp 404. Không retry ở task kiểm tra dữ liệu và gate. Cho flow chạy theo lịch hằng ngày lúc 2 giờ sáng giờ Việt Nam bằng `serve()`. Có test giả lập lỗi mạng hai lần rồi thành công, và test 404 chỉ gọi đúng một lần.

**Lưu ý:** `serve()` là một tiến trình phải luôn chạy. Tắt terminal là hết lịch. Trong thực tế nó chạy trên một máy chủ.

## Bước 3: Gate

Viết ra **quy tắc bằng lời** trước, rồi mới giao:

> Thêm task gate. Nạp champion hiện tại từ registry, chấm lại nó trên đúng tập test của challenger. Chỉ promote khi challenger thắng baseline, và MAE thấp hơn champion ít nhất 1%. Chưa có champion thì chỉ cần thắng baseline. Ghi quyết định, lý do và cả ba con số vào MLflow. Phần quyết định là một hàm thuần, không gọi mạng, để test được mọi trường hợp.

**Kiểm tra:** hàm quyết định cần ít nhất năm test: chưa có champion, thắng rõ, thắng quá ít, thua champion, thua baseline.

**Phải giải thích được:** cấu hình `max_iter=300, learning_rate=0.05` ra 3,46 so với 3,52. Có qua được mức 1% không? Tính tay rồi chạy để đối chiếu.

<details>
<summary>Đáp án</summary>

(3,5174 − 3,4557) / 3,5174 là khoảng 1,75%, nên qua. Nếu đặt mức 2% thì không qua. Mức này là quyết định của bạn, và phải đặt **trước** khi nhìn kết quả.

</details>

## Bước 4: Phá

1. **Ngắt mạng lúc đang tải.** Xóa một file trong `data/raw`, chạy pipeline rồi tắt Wi-Fi. Xem số lần retry trên giao diện. Bật mạng lại, chạy lại. Không được có file cụt.
2. **Xáo nhãn.** Nhờ AI thêm cờ `--shuffle-labels` chỉ dùng cho drill. MAE sẽ quanh 11,9. Gate phải từ chối và `champion` giữ nguyên.
3. **Chạy pipeline hai lần liên tiếp.** Registry có thêm một version thừa không? `champion` có bị đổi vô cớ không?

## Bước 5: Mở rộng

**Batch.** Giao cho AI:

> Viết flow dự đoán 24 giờ tới cho 30 khu vực, ghi ra file Parquet theo ngày, chạy lại thì ghi đè đúng ngày đó. Tách phần tính `hour` và `day_of_week` thành một hàm dùng chung cho `data.py`, `api.py` và batch. Có test chứng minh API và batch ra cùng một số với cùng đầu vào.

**ADR.** Chọn orchestrator, có mẫu sẵn trong `docs/templates/adr.md`. Thêm phương án "cron và Makefile" và nói thật: với một pipeline, một người, cái nào đủ dùng?

## Ghi lại

Trong `docs/metrics.md`: thời gian từng bước, số lần retry. Trong `notes/day-05.md`: chạy lại một bước hai lần có làm sai kết quả không? Trả lời cho **từng bước** trong pipeline của bạn.

## Lỗi hay gặp

| Thấy | Nguyên nhân thường gặp |
| --- | --- |
| Flow chạy nhưng giao diện trống | Pipeline chưa trỏ vào server. Đặt `PREFECT_API_URL=http://127.0.0.1:4200/api` |
| Lịch không chạy | Tiến trình `serve()` đã tắt, hoặc sai múi giờ |
| Gate luôn cho qua | Đang so challenger với chính nó, vì alias đã bị đổi trước khi so |
| Sửa code mà task vẫn trả kết quả cũ | Đang bật cache cho task |

---

[← Lý thuyết](1-theory.md) · [Ngày 5](README.md) · [Ngày 6 →](../day-06/README.md)
