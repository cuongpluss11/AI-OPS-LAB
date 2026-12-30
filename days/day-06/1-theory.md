# Lý thuyết Ngày 6: SLO, canary, shadow

Phần 2: MLOps · Đọc xong thì làm [trắc nghiệm trên web](README.md#trắc-nghiệm-và-thực-hành-trên-web) · Khoảng 1 giờ, theo ước lượng

Hôm nay xoay quanh một câu hỏi: **làm sao thử model mới trên người dùng thật mà không đem tất cả họ ra đánh cược?** Trước hết phải định nghĩa thế nào là "ổn" bằng con số. Có con số thì mới biết khi nào phải dừng.

## 1. SLI, SLO, error budget

| Từ | Nghĩa | Ví dụ cho `/predict` |
| --- | --- | --- |
| **SLI** | Con số đo được | Tỷ lệ request thành công và dưới 200 ms |
| **SLO** | Mục tiêu cho con số đó | 99,5% trong 30 ngày |
| **SLA** | Hợp đồng với khách, vi phạm thì đền | Lab không có |
| **Error budget** | Phần được phép hỏng | 0,5% |

### Vì sao không đặt 100%

Mỗi số 9 thêm vào đắt hơn rất nhiều, mà người dùng thường không nhận ra vì mạng nhà họ còn kém hơn thế. Quan trọng hơn, mục tiêu 100% nghĩa là **không bao giờ được thay đổi gì**.

Error budget biến cuộc cãi nhau giữa "muốn ra nhanh" và "muốn ổn định" thành phép tính:

- Còn budget thì cứ phát hành, cứ thử.
- Hết budget thì dừng tính năng mới, lo sửa độ ổn định.

**Tính tay:** một triệu request mỗi tháng, SLO 99,5% thì được hỏng 5.000 request. Một sự cố làm hỏng 2.000 request là đã tiêu 40% ngân sách tháng.

### Burn rate

Burn rate là tốc độ tiêu ngân sách: tỷ lệ lỗi hiện tại chia cho tỷ lệ lỗi cho phép. Bằng 1 thì vừa đủ dùng hết tháng. Lỗi 5% với SLO 99,5% là 5 / 0,5 = 10, tức 30 ngày ngân sách sẽ hết trong 3 ngày. Google khuyên [cảnh báo theo burn rate](https://sre.google/workbook/alerting-on-slos/) thay cho ngưỡng lỗi cố định, vì nó nói đúng mức độ gấp.

## 2. Bốn cách đưa bản mới ra

| Cách | Làm gì | Người dùng chịu rủi ro | Tốn thêm |
| --- | --- | --- | --- |
| **Thay thẳng** | Tắt cũ, bật mới | 100% | Không |
| **Blue-green** | Chạy hai bản, chuyển 100% một lần, quay lại được ngay | 100%, nhưng ngắn | Gấp đôi máy lúc chuyển |
| **Canary** | Cho 10% dùng bản mới, ổn thì tăng dần | 10% | Ít |
| **Shadow** | Gọi cả hai, chỉ trả kết quả bản cũ | Gần như 0 | Tính toán gấp đôi |

Tên **canary** đến từ con chim hoàng yến mà thợ mỏ mang xuống hầm. Chim gục trước thì người biết mà chạy.

Khi nào dùng cách nào:

- Sợ bản mới **sập hoặc chậm**: canary.
- Sợ bản mới **đoán sai**: shadow trước, vì so được hai kết quả mà không ai bị hại.
- Cần quay lại tức thì, hoặc hai bản không được chạy lẫn nhau: blue-green.

Shadow có bẫy: nếu bản mới có **tác dụng phụ** như gửi email hay trừ tiền thì chạy thử cũng là làm thật. Model chỉ dự đoán nên an toàn.

### Thời gian thử: chuyển xong chưa phải là xong

Với blue-green, bản cũ chỉ cứu được bạn khi nó **còn đang chạy**. Vì vậy sau khi chuyển 100% traffic, giữ bản cũ thêm một khoảng, gọi là **bake time**, và gắn cảnh báo vào khoảng đó:

```text
chuyển sang bản mới → 15 phút thử, bản cũ vẫn bật
                        ├─ cảnh báo kêu  → tự trả traffic về bản cũ
                        └─ không kêu     → tắt bản cũ
```

Chọn dài bao lâu? Phải đủ để cảnh báo **kịp gom đủ mẫu**. Cảnh báo cần 30 phút dữ liệu mà bake time chỉ 15 phút thì nó không bao giờ cứu được bạn.

Kiểu này cần tách ba thứ: **model** (file), **cấu hình chạy** (model nào, máy nào), và **địa chỉ** mà người dùng gọi. Quay lại chỉ là cho địa chỉ trỏ về cấu hình cũ, không train lại và không đổi địa chỉ. SageMaker gọi ba thứ đó là Model, Endpoint Configuration và Endpoint.

## 3. Chia traffic cho đúng

Tung xúc xắc cho từng request thì một người lúc thấy bản cũ, lúc thấy bản mới. Cách tốt hơn là **băm một khóa ổn định**, như mã người dùng hoặc `zone_id`, ra một số từ 0 đến 99. Dưới 10 thì vào canary. Cùng khóa luôn vào cùng bản.

Với taxi, băm theo `zone_id` có nhược điểm: chỉ có 30 khu vực và số chuyến rất khác nhau, nên 10% khu vực có thể không phải là 10% traffic. Băm theo `request_id` thì chia đều hơn. Chọn gì cũng được, miễn là nói được lý do.

Bắt buộc: **mọi metric và log phải có nhãn phiên bản.** Gộp chung thì 10% hỏng bị 90% khỏe che mất.

Ví dụ: canary nhận 10% traffic và lỗi 20%. Tỷ lệ lỗi chung chỉ là khoảng 2%, trông không quá tệ. Tách riêng ra thì canary đang lỗi 20%, tức burn rate là 40.

## 4. Quy tắc dừng, viết trước khi chạy

Con người giỏi bào chữa: "chắc do mạng, chờ thêm chút". Vì vậy viết quy tắc ra **trước**.

| Điều kiện | Hành động |
| --- | --- |
| Canary chưa đủ 100 request | Chờ, chưa kết luận |
| Tỷ lệ lỗi canary trên 5% | Dừng ngay |
| p95 canary cao hơn 1,5 lần bản cũ | Dừng |
| Ổn định 30 phút | Tăng lên 50%, rồi 100% |

**Vì sao cần số mẫu tối thiểu?** Một dịch vụ có tỷ lệ lỗi thật là 1% thì trong 20 request vẫn có khoảng 18% khả năng gặp ít nhất một lỗi, tức nhìn thấy 5%. Kết luận sớm quá là phạt oan.

**So canary với bản cũ cùng lúc**, đừng so với hôm qua. Nếu cả hai cùng chậm thì nguyên nhân nằm ở chỗ khác.

### Điều canary không thấy

Canary bắt được lỗi, chậm, sập. Nó **không** biết model đoán sai, vì đáp án thật phải 24 giờ sau mới có. Chất lượng model được bảo vệ bằng gate ở Ngày 5, shadow, và giám sát ở Ngày 7.

## 5. Công nghệ trong bài

### Canary cần ba mảnh ghép

Không có công cụ nào tên là "canary" trong bài này. Bạn ghép nó từ ba thứ đã biết:

| Mảnh | Vai trò |
| --- | --- |
| **MLflow alias** | `champion` và `challenger` cho biết hai model nào đang thi đấu |
| **Hàm băm trong API** | Chia traffic theo `CANARY_PERCENT` |
| **Prometheus** | Trọng tài: đưa số của từng phiên bản cho vòng lặp quyết định |

Trong hệ thống lớn, việc chia traffic thường do proxy hoặc Kubernetes (Argo Rollouts, Flagger) lo. Nguyên lý giống hệt.

### Hỏi Prometheus từ code

Prometheus có HTTP API, nên vòng lặp canary chỉ cần gửi một câu PromQL rồi đọc con số. Câu tính tỷ lệ không lỗi:

```text
sum(rate(http_requests_total{route="/predict",status!~"5.."}[5m]))
/ sum(rate(http_requests_total{route="/predict"}[5m]))
```

**Ba bẫy:**

- **Không có dữ liệu khác với bằng 0.** Không có request thì phép chia ra `NaN` hoặc rỗng. Coi đó là "0 lỗi" rồi tăng canary là tai nạn kinh điển.
- **Có độ trễ.** Prometheus lấy số theo chu kỳ, vòng lặp cũng có chu kỳ. Canary dừng chậm hơn lúc lỗi bắt đầu.
- **422 thường không tính là lỗi của bạn**, vì client gửi sai. Nhưng nếu 422 tăng vọt ngay sau khi phát hành thì có thể chính bạn vừa đổi luật kiểm tra đầu vào.

### Đổi cấu hình lúc đang chạy

Dừng canary phải nhanh, nên không thể khởi động lại API. Thường có một endpoint quản trị hoặc một nơi giữ cấu hình chung, gọi là **feature flag**. Endpoint đó phải có token. Và nếu API chạy nhiều tiến trình thì mọi tiến trình đều phải nhận được lệnh, không chỉ một.

### Tác vụ nền của FastAPI, dùng cho shadow

Gọi model thứ hai **sau khi** đã trả lời người dùng. Thử lại bằng cách làm model thứ hai chậm 3 giây: p95 của người dùng không được đổi. Đổi nghĩa là shadow của bạn chưa thật sự nằm ngoài đường đi.

## Tự kiểm tra

1. SLO 99,9% trên 2 triệu request một tháng thì được hỏng bao nhiêu?
2. Canary nhận 10% traffic, lỗi 30%, bản cũ không lỗi. Biểu đồ chung hiện bao nhiêu?
3. Canary và blue-green khác nhau ở điểm nào quan trọng nhất?
4. Vì sao không kết luận sau 20 request?
5. Model mới nhanh, không lỗi, qua hết canary. Có chắc là tốt hơn không?
6. Bake time 10 phút, cảnh báo cần 20 phút dữ liệu mới kêu. Hỏng ở đâu?

<details>
<summary>Đáp án</summary>

1. 0,1% của 2.000.000 là 2.000 request.
2. 3%.
3. Canary chỉ để một phần nhỏ người dùng chịu rủi ro. Blue-green chuyển tất cả một lần nhưng quay lại rất nhanh.
4. Quá ít mẫu, một lỗi ngẫu nhiên cũng thành 5%.
5. Không. Canary kỹ thuật không đo độ đúng. Phải đợi số chuyến thật rồi tính MAE.
6. Bản cũ bị tắt trước khi cảnh báo kịp kêu, nên không còn gì để quay lại ngay.

</details>

---

[Ngày 6](README.md) · [Tiếp: trắc nghiệm trên web →](README.md#trắc-nghiệm-và-thực-hành-trên-web)
