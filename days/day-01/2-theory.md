# Lý thuyết cốt lõi Ngày 1

Phần 1: Nền tảng Ops · Chưa quen REST thì đọc [REST API](1-rest.md) trước · Đọc xong thì làm [trắc nghiệm trên web](README.md#trắc-nghiệm-và-thực-hành-trên-web)

Cả ngày xoay quanh một câu hỏi: **khi API chạy trên máy khác, làm sao biết nó còn tốt?** Log cho biết chuyện gì xảy ra với một request. Metric cho biết cả hệ thống đang ra sao. Đọc hết mất khoảng 1 giờ, theo ước lượng.

## 1. Model và baseline

Lab dự báo số chuyến taxi của một khu vực, trong một giờ, trước 24 giờ.

- **Feature** là thông tin đưa vào model: khu vực, giờ, thứ trong tuần, số chuyến cùng giờ hôm qua (`lag_24h`) và cùng giờ tuần trước (`lag_168h`).
- **MAE** là sai số tuyệt đối trung bình. Đoán 10, 20, 30 mà thực tế là 12, 17, 30 thì MAE là (2 + 3 + 0) / 3 = 1,67 chuyến.
- **Baseline** là cách đoán đơn giản nhất: lấy đúng số của giờ này tuần trước. MAE của model là 3,52 và của baseline là 4,19, tức model sai ít hơn 16%. Đứng một mình, số 3,52 không nói lên model tốt hay tệ.
- **Data leakage** là khi model được học thông tin mà lúc dự đoán thật chưa có. Chia dữ liệu ngẫu nhiên khiến model học ngày 20 rồi bị hỏi ngày 19, nên điểm đẹp giả tạo. Vì vậy lab chia theo thời gian.

## 2. API và vòng đời của một request

API biến model thành dịch vụ mà chương trình khác gọi được qua HTTP. Một lần gọi `/predict` đi qua các bước sau:

1. Client gửi `POST /predict` kèm JSON.
2. **Uvicorn** nhận kết nối mạng và chuyển cho ứng dụng.
3. **Middleware** chạy phần trước: ghi giờ bắt đầu, lấy `request_id`.
4. **FastAPI** tìm hàm khớp với đường dẫn, **Pydantic** kiểm tra dữ liệu.
5. Hàm `predict` tạo một dòng feature và gọi model.
6. **Middleware** chạy phần sau: tính độ trễ, ghi metric và log.
7. Client nhận kết quả.

Middleware bọc quanh mọi hàm, nên chỉ viết metric và log một lần. Xem [FastAPI: Middleware](https://fastapi.tiangolo.com/tutorial/middleware/).

| Mã trả về | Nghĩa | Lỗi của ai |
| --- | --- | --- |
| 200 | Thành công | Không có lỗi |
| 404 | Không có đường dẫn này | Người gọi |
| 422 | Dữ liệu sai quy tắc, ví dụ `lag_24h = -1` | Người gọi |
| 500 | Code của bạn hỏng | Bạn |

Phân biệt 4xx và 5xx rất quan trọng khi đặt cảnh báo: 5xx tăng là việc của bạn, còn 4xx tăng thường do phía gọi.

## 3. Nạp model lúc khởi động

Model được nạp một lần, trước khi API nhận request đầu tiên. Nạp trong hàm `predict` thì mỗi request phải đọc file lại, vừa chậm vừa tốn.

Cách này còn cho ta **fail fast**: thiếu file model thì tiến trình thoát ngay với mã lỗi. Công cụ deploy nhìn mã lỗi đó và giữ bản cũ. Nếu service vẫn chạy, nó trông khỏe mạnh nhưng mọi dự đoán đều là lỗi 500, và người dùng phát hiện trước bạn.

Nhớ thêm: `/health` trả `ok` chỉ chứng minh tiến trình còn sống, không chứng minh dự đoán còn đúng.

## 4. Log

Log là nhật ký từng sự kiện. Hai cách ghi cùng một request:

```text
Predict xong cho zone 74, mất 80ms
```

```json
{"time": "2026-12-27 04:32:49,809", "level": "INFO", "message": "request", "request_id": "test-123", "method": "POST", "route": "/predict", "status": 200, "duration_ms": 79.93}
```

Dòng đầu dễ đọc bằng mắt. Dòng sau thì máy lọc được, ví dụ mọi request có `status` là 500 và `duration_ms` trên 1000. Đó là **structured log**.

**`request_id`** là mã riêng của mỗi request. Nhiều request chạy cùng lúc nên log của chúng xen lẫn nhau, lọc theo mã này thì ra đúng câu chuyện của một request. API nhận mã từ header `X-Request-ID` nếu có, để nối được log của nhiều service, rồi trả lại mã cho client để họ báo lỗi kèm mã.

Không ghi mật khẩu, API key hay dữ liệu cá nhân vào log.

## 5. Metric

Metric là con số cộng dồn của rất nhiều request. Nó rẻ hơn log, vì một triệu request vẫn chỉ là vài con số tăng lên. API đưa số ra ở `/metrics`, và Prometheus định kỳ đến đọc. Có ba [loại](https://prometheus.io/docs/concepts/metric_types/) hay gặp:

| Loại | Hành vi | Ví dụ |
| --- | --- | --- |
| Counter | Chỉ tăng, về 0 khi khởi động lại | Tổng số request |
| Gauge | Lên xuống tùy ý | Số request đang xử lý |
| Histogram | Đếm giá trị rơi vào từng khoảng | Độ trễ |

Tổng số của counter ít có ích, thứ cần xem là **tốc độ tăng**. Trong Prometheus, `rate(http_requests_total[5m])` là số request mỗi giây, tính trung bình trong 5 phút.

**Label** chia nhỏ một metric, ví dụ theo `route` và `status`. Mỗi tổ hợp giá trị tạo ra một chuỗi số riêng. 5 route nhân 4 status là 20 chuỗi, vẫn ổn. Thêm `request_id` thì mỗi request thành một chuỗi mới và bộ nhớ cạn dần. Prometheus cũng [khuyên không dùng](https://prometheus.io/docs/practices/naming/) những thứ như mã người dùng hay email làm label.

Quy tắc dễ nhớ: thứ có vô số giá trị thì để trong log, thứ có ít giá trị thì làm label.

## 6. Độ trễ: p50, p95 và histogram

Giả sử có 100 request: 90 cái mất 50 ms, 10 cái mất 2.000 ms.

| Cách đo | Kết quả | Cho thấy gì |
| --- | --- | --- |
| Trung bình | 245 ms | Không request nào thực sự như vậy |
| p50 | 50 ms | Trải nghiệm của người dùng điển hình |
| p95 | 2.000 ms | Có một nhóm người dùng đang rất chậm |

p95 là mức mà 95% request nhanh hơn hoặc bằng. Vì vậy ta báo cáo p50 cùng p95, không dùng trung bình.

Histogram không lưu từng độ trễ mà chỉ đếm theo khoảng, gọi là **bucket**. Các số này cộng dồn, `le` nghĩa là “nhỏ hơn hoặc bằng”. Đây là kết quả thật của lab khi chạy thử:

| Bucket (`le`) | Số request |
| --- | --- |
| 0,05 giây | 33 |
| 0,1 giây | 1.492 |
| 0,25 giây | 1.502 |

p95 là request thứ 1.427 trên 1.502, nên nằm giữa 50 và 100 ms. Prometheus giả định các request rải đều trong khoảng đó và ước lượng khoảng 98 ms. Trong khi đó, công cụ load test đo được 64 ms.

Histogram không sai, chỉ là bucket quá rộng. Bài học: **p95 từ histogram là ước lượng, và nên đặt ranh giới bucket dày ở vùng độ trễ bạn quan tâm**. Tài liệu Prometheus có [thêm ví dụ](https://prometheus.io/docs/practices/histograms/). Tài liệu này cũng nhắc không lấy trung bình p95 của nhiều máy, vì con số đó vô nghĩa. Hãy cộng bucket rồi mới tính.

## 7. Dùng metric và log cùng nhau

Một lần xử lý sự cố thường đi như sau:

1. **Metric** báo tỷ lệ 5xx của `/predict` tăng từ 0% lên 8%.
2. Chia theo label để biết lỗi nằm ở route nào, bắt đầu lúc nào.
3. **Log** lọc `status` 500 trong khoảng đó để thấy lỗi cụ thể.
4. Lấy một `request_id` và đọc trọn câu chuyện của request ấy.

Loại dữ liệu thứ ba là **trace**, ghi thời gian từng bước bên trong một request. Bạn học nó ở ngày 10.

Với ML còn một tầng nữa: API trả 200, p95 đẹp, mà dự đoán vẫn sai vì dữ liệu đã đổi. Đó là **drift**, học ở ngày 7.

## 8. Công nghệ trong bài

### Prometheus client: để API tự khai số liệu

**Chữa nỗi đau:** muốn biết tỷ lệ lỗi mà phải đếm từng dòng log.

Thư viện `prometheus-client` giữ các con số **trong bộ nhớ của API** rồi in ra ở `/metrics`. Prometheus tới lấy theo chu kỳ.

| Loại | Đặc điểm | Dùng cho |
| --- | --- | --- |
| **Counter** | Chỉ tăng, về 0 khi khởi động lại | Số request, số lỗi |
| **Gauge** | Lên xuống được | Bộ nhớ, số request đang chờ |
| **Histogram** | Đếm vào từng khoảng giá trị | Độ trễ, để tính p95 |

**Bẫy:** mỗi tổ hợp label là một chuỗi số liệu riêng. Đưa `request_id` hay URL thô vào label thì số chuỗi tăng vô hạn và làm Prometheus hết bộ nhớ. Thông tin riêng của từng request thuộc về log.

### Middleware và `finally`: chỗ đặt phép đo

Middleware là lớp code bọc quanh mọi request, nên viết phép đo một lần là đủ cho mọi route. Phải ghi số trong khối `finally`, vì khối này chạy cả khi code bên trong ném lỗi. Đặt sau lời gọi thông thường thì đúng những request bị lỗi lại không được đếm.

### Locust: giả làm nhiều người dùng

**Chữa nỗi đau:** API chạy tốt khi một mình bạn bấm, rồi gục khi có 50 người.

Bạn viết hành vi của một người dùng bằng Python, Locust nhân lên thành nhiều người và báo p50, p95, tỷ lệ lỗi.

- Con số chỉ có nghĩa khi ghi kèm **mức tải**, ví dụ "p95 64 ms ở 50 request mỗi giây".
- Tăng tải dần. Điểm p95 bắt đầu vọt lên là giới hạn của hệ thống.
- Đừng đo API đang chạy với `--reload`, chế độ đó chỉ để viết code.

### pydantic-settings: cấu hình nằm ngoài code

**Chữa nỗi đau:** sửa code mỗi lần đổi nơi chạy, hoặc lỡ commit API key.

Bạn khai báo một class liệt kê các biến cần có và kiểu của chúng. Giá trị lấy theo thứ tự: biến môi trường, file `.env`, rồi mặc định. Thiếu biến bắt buộc thì app **dừng ngay lúc khởi động**, dễ sửa hơn nhiều so với lỗi giữa chừng. Commit `.env.example` để người khác biết cần gì, không commit `.env`.

## Tự kiểm tra

Trả lời thành lời trước, rồi mới mở đáp án.

<details>
<summary>1. MAE của model là 3,52. Vì sao chưa thể nói model tốt?</summary>

Cần so với baseline. Nó chỉ có ý nghĩa khi biết cách đoán đơn giản đạt 4,19.

</details>

<details>
<summary>2. Muốn biết vì sao một người dùng cụ thể bị lỗi, xem metric hay log?</summary>

Log, lọc theo `request_id`. Metric đã gộp mọi request nên không còn thông tin của từng người.

</details>

<details>
<summary>3. Vì sao không đưa URL thô vào label?</summary>

Ai cũng gọi được URL bất kỳ, nên số giá trị là vô hạn và mỗi giá trị tạo một chuỗi mới. Dùng mẫu route như `/predict`, còn URL lạ thì gộp chung thành `unmatched`.

</details>

<details>
<summary>4. Code ném lỗi giữa chừng thì request đó có được đếm không?</summary>

Chỉ khi bạn ghi metric trong `finally`. Nếu ghi sau `call_next` theo cách thông thường, dòng đó bị bỏ qua và đúng những request lỗi lại biến mất khỏi số đo.

</details>

<details>
<summary>5. p50 không đổi nhưng p95 tăng gấp ba. Chuyện gì đang xảy ra?</summary>

Đa số vẫn nhanh, nhưng một nhóm nhỏ request chậm đi nhiều. Hãy tìm điểm chung của nhóm đó, ví dụ cùng route hoặc cùng thời điểm.

</details>

<details>
<summary>6. Vì sao thiếu model thì nên dừng ngay lúc khởi động?</summary>

Lỗi lộ ra lúc deploy, khi bản cũ còn phục vụ được. Chạy tiếp thì lỗi chuyển sang người dùng.

</details>

Trả lời được 5 trên 6 câu thì sang [trắc nghiệm trên web](README.md#trắc-nghiệm-và-thực-hành-trên-web).

---

[Roadmap](../../ROADMAP.md) · [Trắc nghiệm trên web →](README.md#trắc-nghiệm-và-thực-hành-trên-web)
