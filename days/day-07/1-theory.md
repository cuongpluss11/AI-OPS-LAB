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

## 6. Train lại không phải thuốc tiên

Drift báo lên thì hỏi theo thứ tự:

1. **Dữ liệu hỏng hay thế giới đổi?** Một cột bỗng toàn 0 là lỗi đường ống. Train lại lúc đó là dạy model học rác.
2. Đã có **đủ dữ liệu mới** chưa?
3. Model mới có thắng cả model cũ lẫn baseline trên dữ liệu mới không?

Mình thử train lại bằng ba tuần đầu tháng 4 rồi chấm trên tuần cuối: model mới 0,66, model cũ 1,46, baseline 0,76. Lần này train lại có ích. Nhưng nếu model mới ra 0,80 thì đúng việc cần làm là **dùng baseline**, và gate phải nói ra được điều đó.

## Tự kiểm tra

1. Vì sao log và độ trễ không phát hiện được drift?
2. MAE giảm một nửa. Có chắc model tốt lên không?
3. Data drift và concept drift, loại nào phải có nhãn thật mới chắc?
4. Một cột đột nhiên toàn 0. Có nên tự động train lại không?
5. Vì sao phải cảnh báo khi job drift ngừng chạy?

<details>
<summary>Đáp án</summary>

1. Code vẫn chạy đúng và nhanh. Chỉ con số dự đoán là sai so với thực tế.
2. Không. Có thể giá trị thật nhỏ đi. Phải so với baseline và xem sai số tương đối.
3. Concept drift, vì quy luật giữa đầu vào và kết quả đã đổi.
4. Không. Đó nhiều khả năng là lỗi dữ liệu, train lại sẽ học rác.
5. Không có số mới thì biểu đồ đứng yên ở giá trị cũ, trông như mọi thứ vẫn ổn.

</details>

---

[Ngày 7](README.md) · [Tiếp: trắc nghiệm trên web →](README.md#trắc-nghiệm-và-thực-hành-trên-web)
