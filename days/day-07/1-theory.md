# Lý thuyết Ngày 7: Giám sát, drift, train lại

Phần 2: MLOps · Đọc xong thì làm [trắc nghiệm trên web](README.md#trắc-nghiệm-và-thực-hành-trên-web) · Khoảng 1 giờ, theo ước lượng

Hôm nay xoay quanh một câu hỏi: **model tệ đi trong im lặng, làm sao biết trước khi người dùng than?** API vẫn trả 200, vẫn nhanh, nên những gì gắn ở Ngày 1 không thấy được chuyện này.

## 1. Hai tầng giám sát

| Tầng | Câu hỏi | Số đo |
| --- | --- | --- |
| **Hệ thống** | API có sống không? | Độ trễ, traffic, lỗi, độ bão hòa |
| **Model** | Dự đoán có đúng không? | Sai số thật, drift đầu vào, drift đầu ra |

Bốn số ở tầng hệ thống được Google gọi là [four golden signals](https://sre.google/sre-book/monitoring-distributed-systems/). **Độ bão hòa** là mức gần đầy của CPU, bộ nhớ, hàng đợi. Nó báo trước, còn lỗi chỉ báo khi đã muộn.

## 2. Nhãn tới muộn

Cách chắc nhất để biết model đúng hay sai là so với thực tế. Nhưng thực tế thường tới muộn: taxi thì 24 giờ, khoản vay có trả được không thì hàng tháng, hàng năm. Trong lúc chờ, ta theo dõi **dấu hiệu thay thế**:

| Dấu hiệu | Nhanh? | Chắc? |
| --- | --- | --- |
| Dữ liệu vào thiếu, sai kiểu, lạ | Ngay | Chỉ biết đầu vào hỏng |
| **Data drift:** phân phối đầu vào lệch so với lúc train | Ngay | Có thể vô hại |
| **Prediction drift:** phân phối dự đoán lệch | Ngay | Có thể vô hại |
| Sai số thật | Muộn | Chắc nhất |

Phân biệt lại hai loại drift:

- **Data drift:** đầu vào đổi, quy luật giữ nguyên. Khách đông hơn nhưng vẫn đi lại như cũ.
- **Concept drift:** quy luật đổi. Cùng là 18 giờ thứ Sáu, trước đông nay vắng. Nhìn đầu vào chưa chắc thấy, phải có nhãn thật.

### Thiết kế đường về cho kết quả thật

Nhãn thật không tự tìm đến bạn. Phải nghĩ từ lúc thiết kế API: **ai báo lại kết quả, và ghép với dự đoán nào?**

- Mỗi dự đoán có một mã, ví dụ `prediction_id`, và được lưu lại.
- Khi biết kết quả, ứng dụng gửi về kèm mã đó.
- Ghi một dòng log có cấu trúc cho mỗi cặp, để hệ thống giám sát tính được tỷ lệ đúng.

Có bài toán nhãn về rất nhanh. Trang bán sách biết ngay người dùng có mua cuốn vừa được gợi ý không, nên tỷ lệ trúng gần như là thời gian thực. Trợ lý tài liệu của bạn thì có nút thích và không thích. Tín hiệu đó nhanh nhưng nghiêng, vì đa số người dùng không bấm gì.

## 3. Đo drift bằng cách nào

Ý tưởng: so hai biểu đồ cột, một của lúc train, một của bây giờ. **PSI** gộp độ lệch của mọi cột thành một số. Với mỗi cột, `a` là tỷ lệ lúc train, `b` là tỷ lệ hiện tại:

```text
PSI = tổng của (b − a) × ln(b / a)
```

**Tính tay:** lúc train có 50% giờ vắng, 50% giờ đông. Bây giờ là 80% và 20%.

```text
(0,8 − 0,5) × ln(0,8 / 0,5) = 0,3 × 0,470 = 0,141
(0,2 − 0,5) × ln(0,2 / 0,5) = −0,3 × −0,916 = 0,275
PSI = 0,416
```

Quy ước hay dùng: dưới 0,1 là ổn, 0,1 đến 0,25 là đáng để ý, trên 0,25 là lệch rõ. Đây là kinh nghiệm truyền miệng, không phải định luật.

Đo trên dữ liệu của lab, so với tập train:

| Feature | 7 ngày cuối tháng 2 | Tháng 4/2020 |
| --- | --- | --- |
| `lag_24h` | 0,002 | 3,55 |
| `lag_168h` | 0,006 | 3,44 |
| `hour` | 0 | 0 |

`hour` không lệch vì ngày nào cũng có 24 giờ. **Evidently** làm sẵn phép so này cho mọi cột và tự chọn phép đo. Mặc định, nó báo cả bảng bị drift khi từ [một nửa số cột](https://docs.evidentlyai.com/metrics/preset_data_drift) bị lệch. Ở đây chỉ hai trên năm feature lệch, là 40%, nên **mặc định đó có thể không báo gì**. Đây là lý do phải hiểu ngưỡng thay vì tin mặc định.

## 4. Bất ngờ: MAE giảm mà model lại hỏng

Đây là số thật khi đem model của lab, train bằng tháng 1 và 2, sang dự đoán tháng 4:

| | Cuối tháng 2 | Tháng 4 |
| --- | --- | --- |
| MAE của model | 3,52 | **1,52** |
| MAE của baseline | 4,19 | 0,78 |
| Số chuyến trung bình mỗi giờ | khoảng 14 | 1,03 |
| Tổng sai số so với tổng số chuyến | 25% | **148%** |

Nhìn mỗi MAE thì tưởng model giỏi lên gấp đôi. Thật ra thành phố vắng hẳn nên sai số tính bằng chuyến phải nhỏ đi. So với lượng khách thì model sai tệ hơn gấp nhiều lần, và **thua cả cách đoán "giống tuần trước"**.

Bài học: đừng đặt cảnh báo trên MAE đứng một mình. Hãy theo dõi **MAE so với baseline** và **sai số tương đối**. Baseline đi theo model tới tận production, không chỉ dùng một lần lúc train.

## 5. Từ con số tới hành động

```text
job drift → Prometheus → luật cảnh báo → Alertmanager → người, hoặc flow train lại
```

Job drift chạy theo lịch rồi tắt, nên Prometheus không kịp tới lấy số. Có hai cách: job đẩy số vào **Pushgateway**, hoặc ghi vào chỗ mà một service luôn chạy đọc ra.

### Cảnh báo tốt

Mỗi cảnh báo phải trả lời được: *người nhận cần làm gì ngay?* Không có việc gì để làm thì đưa lên dashboard, đừng gọi người ta dậy. Báo nhầm quá nhiều thì người ta sẽ lờ đi cả cảnh báo thật, gọi là **alert fatigue**.

- Dùng `for: 10m` để tình trạng phải kéo dài mới báo.
- Mỗi cảnh báo có link tới đúng mục trong runbook.
- Cảnh báo cả khi **mất số liệu**. Job drift chết thì biểu đồ đứng yên trông rất đẹp.

### Cùng một cảnh báo, hai cách xử lý

Cảnh báo "chất lượng model thấp" kêu. Phải làm gì? Tùy lúc nó kêu:

| Lúc cảnh báo kêu | Nhiều khả năng là | Việc nên làm |
| --- | --- | --- |
| Vừa đưa bản mới lên, còn trong bake time của Ngày 6 | Bản mới kém | Quay lại bản cũ |
| Hệ thống chạy ổn định đã lâu | Thế giới đổi | Kiểm tra dữ liệu, rồi train lại |

Nếu không phân biệt, bạn sẽ train lại ngay giữa lúc đang quay về bản cũ, và hai việc giẫm lên nhau. Vì vậy trước khi train lại, code phải hỏi hai câu: **có đang deploy không?** và **pipeline có đang chạy không?** Một trong hai là có thì thôi.

Cảnh báo này cũng cần **số mẫu tối thiểu**, giống canary ở Ngày 6. Ba lượt mua trượt cả ba là chuyện thường. Ba nghìn lượt mà chỉ trúng 10% mới là tin xấu.

Phân biệt theo thời điểm chỉ là phỏng đoán tốt. Thế giới vẫn có thể đổi đúng lúc bạn deploy. Khi đó quay về bản cũ mà cảnh báo vẫn kêu, và lần này nó dẫn tới train lại.

## 6. Train lại không phải thuốc tiên

Drift báo lên thì hỏi theo thứ tự:

1. **Dữ liệu hỏng hay thế giới đổi?** Một cột bỗng toàn 0 là lỗi đường ống. Train lại lúc đó là dạy model học rác.
2. Đã có **đủ dữ liệu mới** chưa?
3. Model mới có thắng cả model cũ lẫn baseline trên dữ liệu mới không?

Gom dữ liệu mới cũng có bẫy: cảnh báo kêu hai lần thì cùng một đoạn log có thể được thêm vào tập train hai lần. Phải lọc trùng theo mã dự đoán, đúng tinh thần idempotent của Ngày 5.

Mình thử train lại bằng ba tuần đầu tháng 4 rồi chấm trên tuần cuối: model mới 0,66, model cũ 1,46, baseline 0,76. Lần này train lại có ích. Nhưng nếu model mới ra 0,80 thì đúng việc cần làm là **dùng baseline**, và gate phải nói ra được điều đó.

## 7. Công nghệ trong bài

### Evidently: báo cáo drift làm sẵn

**Chữa nỗi đau:** tự viết công thức và biểu đồ cho từng feature.

Đưa vào hai bảng, dữ liệu tham chiếu và dữ liệu hiện tại, Evidently trả về báo cáo HTML và các con số.

**Bẫy lớn:** nó **không mặc định dùng PSI**. Theo [tài liệu](https://docs.evidentlyai.com/metrics/explainer_drift), với cột số có trên 1.000 dòng tham chiếu, nó dùng khoảng cách Wasserstein, ngưỡng 0,1. Ngưỡng 0,25 trong bài là của PSI, nên phải chọn PSI rõ ràng. So số của cách này với ngưỡng của cách kia là kết luận sai.

### Pushgateway: chỗ gửi số cho việc chạy rồi tắt

Prometheus tự đi lấy số, nhưng job drift chạy một phút rồi biến mất, nên không có gì để lấy. Pushgateway giữ hộ con số cuối cùng.

**Bẫy:** nó [không bao giờ quên](https://prometheus.io/docs/practices/pushing/) số đã nhận. Job chết một tháng thì biểu đồ vẫn hiện con số đẹp của tháng trước. Vì vậy luôn gửi kèm **thời điểm chạy thành công gần nhất**, và cảnh báo khi nó quá cũ.

### Alertmanager: từ luật tới người nhận

| Việc | Ai làm |
| --- | --- |
| Kiểm tra luật, ví dụ PSI trên 0,25 | Prometheus |
| Gộp cảnh báo giống nhau, tắt tạm, chọn nơi gửi | Alertmanager |
| Làm gì đó | Người, hoặc một webhook |

- **`for: 5m`** nghĩa là điều kiện phải đúng liên tục 5 phút mới báo. Trong lúc chờ, cảnh báo ở trạng thái `Pending`. Nó lọc bớt báo động giả.
- **Webhook** là địa chỉ mà Alertmanager gọi tới, ở đây dùng để chạy train lại. Phải có token, và phải chịu được việc bị gọi hai lần.
- Mỗi cảnh báo nên kèm link tới đúng mục trong runbook. Cảnh báo mà người nhận không biết làm gì thì chỉ là tiếng ồn.

### Dashboard tốt trông ra sao

Bốn ô là đủ để bắt đầu: traffic, tỷ lệ lỗi, độ trễ, mức dùng tài nguyên. Vẽ đường SLO lên ô độ trễ. Thử nghiệm: che tiêu đề đi, người khác nhìn 10 giây có biết hệ thống đang khỏe hay ốm không?

## Tự kiểm tra

1. Vì sao log và độ trễ không phát hiện được drift?
2. MAE giảm một nửa. Có chắc model tốt lên không?
3. Data drift và concept drift, loại nào phải có nhãn thật mới chắc?
4. Một cột đột nhiên toàn 0. Có nên tự động train lại không?
5. Vì sao phải cảnh báo khi job drift ngừng chạy?
6. Cảnh báo chất lượng kêu 5 phút sau khi deploy. Train lại hay quay lại bản cũ?

<details>
<summary>Đáp án</summary>

1. Code vẫn chạy đúng và nhanh. Chỉ con số dự đoán là sai so với thực tế.
2. Không. Có thể giá trị thật nhỏ đi. Phải so với baseline và xem sai số tương đối.
3. Concept drift, vì quy luật giữa đầu vào và kết quả đã đổi.
4. Không. Đó nhiều khả năng là lỗi dữ liệu, train lại sẽ học rác.
5. Không có số mới thì biểu đồ đứng yên ở giá trị cũ, trông như mọi thứ vẫn ổn.
6. Quay lại bản cũ trước, vì thứ vừa thay đổi là model. Quay lại rồi mà vẫn kêu thì mới xem xét train lại.

</details>

---

[Ngày 7](README.md) · [Tiếp: trắc nghiệm trên web →](README.md#trắc-nghiệm-và-thực-hành-trên-web)
