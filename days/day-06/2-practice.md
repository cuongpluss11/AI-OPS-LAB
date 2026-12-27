# Thực hành Ngày 6: SLO, canary, shadow

Phần 2: MLOps · Đọc [lý thuyết](1-theory.md) trước · Cách làm việc với AI: xem [ROADMAP](../../ROADMAP.md#học-với-ai-mà-vẫn-hiểu-bản-chất)

| Bước | Việc | Phần | Thời gian ước lượng |
| --- | --- | --- | --- |
| [1](#bước-1-định-nghĩa-slo) | Định nghĩa SLO | Lõi | 30 phút |
| [2](#bước-2-canary-10) | Canary 10% | Lõi | 75 phút |
| [3](#bước-3-quy-tắc-dừng) | Quy tắc dừng tự động | Lõi | 60 phút |
| [4](#bước-4-phá) | Phá | Lõi | 30 phút |
| [5](#bước-5-mở-rộng) | Shadow, so sánh các cách | Mở rộng | 60 phút |

## Bước 1: Định nghĩa SLO

Không cần AI. Tự viết `docs/slo.md`, nửa trang:

1. Ai dùng API này, họ khó chịu khi nào?
2. SLI là gì, tính bằng câu PromQL nào?
3. Mục tiêu bao nhiêu? Lấy p95 bạn đo ở Ngày 1 làm gốc, đừng đặt theo cảm giác.
4. Hết error budget thì bạn sẽ ngừng làm việc gì?

Câu PromQL tính tỷ lệ request không bị lỗi 5xx:

```text
sum(rate(http_requests_total{route="/predict",status!~"5.."}[5m]))
/ sum(rate(http_requests_total{route="/predict"}[5m]))
```

**Tự hỏi:** vì sao 422 không tính là lỗi của mình? Khi nào thì nên tính?

## Bước 2: Canary 10%

**Giao cho AI:**

> Cho API nạp hai model: `champion` và `challenger` từ MLflow. Biến `CANARY_PERCENT` quyết định phần traffic vào challenger, mặc định 0. Chia bằng cách băm `request_id` nên cùng ID luôn vào cùng model. Thêm nhãn `model_version` vào metric đếm request và độ trễ, thêm vào log và response. Challenger không nạp được lúc khởi động thì API vẫn chạy với champion và ghi log cảnh báo. Test: 10.000 ID thì tỷ lệ nằm trong khoảng 9% đến 11%, và cùng ID luôn ra cùng kết quả.

**Kiểm tra:** chạy Locust, rồi xem mỗi phiên bản nhận bao nhiêu request:

```text
sum by (model_version) (rate(http_requests_total{route="/predict"}[1m]))
```

**Phải giải thích được:** vì sao champion hỏng lúc khởi động thì phải dừng, còn challenger hỏng thì không?

## Bước 3: Quy tắc dừng

Viết bảng quy tắc của riêng bạn trước. Rồi giao:

> Viết `demand/canary.py`. Có một hàm thuần nhận số request, số lỗi, p95 của hai phiên bản, trả về `wait`, `stop` hoặc `promote` kèm lý do, theo bảng quy tắc này: [dán bảng của bạn]. Một vòng lặp hỏi Prometheus mỗi 10 giây và áp dụng quyết định. Khi `stop` thì đưa `CANARY_PERCENT` về 0 mà không phải khởi động lại API. Endpoint để đổi phần trăm phải cần token, không mở công khai. Prometheus không trả lời thì coi như chưa biết, không được `promote`.

**Phải giải thích được:** câu cuối trong yêu cầu ngăn chuyện gì?

<details>
<summary>Đáp án</summary>

Mất số liệu không có nghĩa là không có lỗi. Rất nhiều hệ thống tự động coi "không có dữ liệu" là "0 lỗi" và đẩy bản hỏng ra cho mọi người. Không biết thì phải chọn phía an toàn.

</details>

## Bước 4: Phá

1. Nhờ AI thêm biến `CHALLENGER_FAIL_RATE=0.2`, chỉ có tác dụng khi bật chế độ drill.
2. Đoán trước: ở 50 request mỗi giây và canary 10%, mất bao lâu để đủ 100 mẫu?
3. Chạy Locust, bật lỗi, bấm giờ tới lúc canary bị dừng.
4. Nhìn cả hai biểu đồ: tỷ lệ lỗi chung và tỷ lệ lỗi theo phiên bản.

<details>
<summary>Đáp án câu 2</summary>

Canary nhận 5 request mỗi giây, nên cần khoảng 20 giây. Thời gian dừng thực tế dài hơn, vì còn chu kỳ Prometheus lấy số và chu kỳ của vòng lặp.

</details>

## Bước 5: Mở rộng

- **Shadow:** gọi challenger ở nền **sau khi** đã trả lời người dùng, ghi lại cả hai kết quả. Vẽ biểu đồ chênh lệch. Kiểm tra bằng cách làm challenger chậm 3 giây: p95 của người dùng không được tăng.
- **So sánh:** viết nửa trang về batch, online, blue-green cho chính bài toán taxi, và chọn một.

## Ghi lại

Trong `docs/metrics.md`: p95 và tỷ lệ lỗi của từng phiên bản, thời gian từ lúc lỗi tới lúc dừng, số request bị hỏng trong lúc đó. Trong `notes/day-06.md`: canary khác blue-green ở đâu? Khi nào chọn batch?

## Lỗi hay gặp

| Thấy | Nguyên nhân thường gặp |
| --- | --- |
| Canary nhận 0% | Client gửi `X-Request-ID` cố định, nên luôn băm ra một chỗ |
| p95 trả về `NaN` | Không có request nào trong khoảng thời gian đang hỏi |
| Dừng canary rồi mà vẫn có lỗi | API chạy nhiều tiến trình, chỉ một tiến trình nhận lệnh |
| Phiên bản cũ biến mất khỏi biểu đồ | Bình thường sau khi khởi động lại. Counter cũ không còn được cập nhật |

---

[← Lý thuyết](1-theory.md) · [Ngày 6](README.md) · [Ngày 7 →](../day-07/README.md)
