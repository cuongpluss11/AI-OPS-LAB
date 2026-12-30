# Lý thuyết Ngày 5: Pipeline và gate cho model

Phần 2: MLOps · Đọc xong thì làm [trắc nghiệm trên web](README.md#trắc-nghiệm-và-thực-hành-trên-web) · Khoảng 1 giờ, theo ước lượng

Hôm nay xoay quanh một câu hỏi: **nếu tháng nào cũng phải train lại, bạn có dám để máy tự làm lúc nửa đêm không?** Muốn dám thì cần hai thứ: pipeline chịu được lỗi, và một cái cổng chặn model kém.

## 1. Pipeline và orchestrator

**Pipeline** là chuỗi bước, bước sau dùng kết quả của bước trước:

```text
tải → kiểm tra → tạo feature → train → đánh giá → gate → đăng ký
```

Sơ đồ như vậy gọi là **DAG**: đồ thị có hướng, không có vòng lặp. Không có vòng thì mới biết bước nào chạy trước.

Một file bash cũng chạy được chuỗi này. **Orchestrator** như Prefect thêm vào những thứ mà bash không có:

| Nhu cầu | Bash và cron | Orchestrator |
| --- | --- | --- |
| Bước 1 lỗi mạng | Hỏng cả chuỗi | Thử lại riêng bước đó |
| Biết đêm qua chạy ra sao | Mò trong log | Có lịch sử từng bước |
| Biết đã hỏng | Khi có người than | Báo ngay |

Trong Prefect, **flow** là cả pipeline, **task** là một bước.

## 2. Retry: thử lại cho đúng

Chỉ thử lại với lỗi **tạm thời**, tức lỗi có thể tự hết: mất mạng, server bận.

| Lỗi | Thử lại? |
| --- | --- |
| Hết giờ chờ, 503, mất kết nối | Có |
| 404, sai tên file | Không. Thử 100 lần vẫn sai |
| Dữ liệu thiếu cột | Không. Phải có người xem |
| Gate từ chối model | Không. Đó là kết quả đúng, không phải lỗi |

Giữa hai lần thử phải **chờ lâu dần** (exponential backoff): 1, 2, 4 giây. Thêm một ít **ngẫu nhiên** (jitter) để nhiều máy không cùng thử lại đúng một lúc và đánh sập server vừa hồi phục. Bạn đã làm đúng kỹ thuật này trong BTL ByteMe, lớp `TransientRetryExecutor`.

## 3. Idempotent: chạy lại không sao

**Idempotent** nghĩa là chạy một lần hay năm lần thì kết quả cuối vẫn như nhau. Nút gọi thang máy là idempotent: bấm thêm không gọi thêm thang. Nút "chuyển 100 nghìn" thì không.

Có retry thì **bắt buộc** phải có tính chất này, vì một bước có thể đã làm xong rồi mới mất kết nối, và sẽ bị chạy lại.

| Bước | Cách làm hỏng | Cách làm đúng |
| --- | --- | --- |
| Tải file | Ghi thẳng vào tên cuối. Đứt giữa chừng để lại file cụt, lần sau tưởng đã có | Ghi vào file `.part`, xong mới đổi tên |
| Ghi dự đoán | `INSERT` thêm dòng, chạy lại là trùng | Ghi đè theo khóa ngày và khu vực |
| Đăng ký model | Mỗi lần chạy lại thêm một version giống hệt | Kiểm tra run đã đăng ký chưa |

Mở `download_month` trong `data.py`: nó dùng đúng cách `.part` ở dòng đầu bảng.

## 4. Gate: model mới phải chứng minh mình tốt hơn

Model đang chạy là **champion**, model mới train là **challenger**. Gate chỉ đổi champion khi challenger thắng.

Bốn điều kiện để cuộc thi công bằng:

1. **Cùng tập test.** Champion phải được chấm **lại** trên tập test hiện tại. Lấy điểm cũ của nó ra so là sai, vì điểm đó tính trên tháng khác.
2. **Tập test mà cả hai chưa từng học.** Nếu champion từng train trên những ngày này thì nó được lợi thế không công bằng.
3. **Phải thắng cả baseline.** Tốt hơn một champion đã hỏng thì vẫn có thể là hỏng.
4. **Thắng đủ nhiều.** Hơn 0,01 có thể chỉ là nhiễu. Đặt mức tối thiểu, ví dụ 1%.

Có gate, trường hợp xấu nhất là *giữ nguyên bản cũ*. Đó là lý do dám để máy tự chạy.

Mình thử xáo trộn nhãn rồi train: MAE là 11,89, tệ hơn nhiều so với baseline 4,19. Quá trình train **không báo lỗi gì cả**. Chỉ có gate mới bắt được.

### Model hỏng mà được điểm cao

Gate chỉ so các con số, nên phần **chấm điểm** phải không bị lừa. Hai kiểu hay gặp:

- **Điểm là `NaN`.** Trong Python, mọi phép so sánh lớn nhỏ với `NaN` đều ra `False`. Viết `if mae_moi > mae_cu: từ chối` thì model có MAE là `NaN` sẽ **lọt qua**. Hãy viết ngược lại: chỉ đồng ý khi chứng minh được là tốt hơn, còn lại thì từ chối.
- **Mọi thứ bằng điểm nhau.** Với bài toán xếp hạng như gợi ý hay tìm kiếm, model hỏng có thể cho mọi kết quả cùng một điểm. Nếu code xếp đáp án đúng lên trước khi hòa thì model đó được điểm tuyệt đối. Khi hòa, phải xếp đáp án đúng xuống cuối.

### Gate cho qua rồi, có cần người duyệt không?

| | Tự deploy khi qua gate | Chờ người bấm duyệt |
| --- | --- | --- |
| Hợp khi | Train lại thường xuyên, quay lại dễ | Sai một lần là đắt, hoặc luật yêu cầu |
| Cái giá | Tin hoàn toàn vào những gì gate đo | Chậm, và người duyệt dễ bấm cho xong |

Nếu có người duyệt thì thông báo phải đủ để quyết định ngay: điểm mới, điểm cũ, dữ liệu nào, và cách duyệt. Tin nhắn "Có model mới" không giúp ai quyết định được gì. Lần chạy thất bại cũng phải báo, kèm lý do.

## 5. Batch và online

| | Online (API) | Batch |
| --- | --- | --- |
| Khi nào tính | Khi có người hỏi | Tính sẵn theo lịch |
| Ưu điểm | Dùng được dữ liệu mới nhất | Rẻ, đơn giản, lỗi thì chạy lại |
| Nhược điểm | Phải luôn sống, phải nhanh | Kết quả có thể đã cũ |

Dự báo taxi trước 24 giờ, mỗi giờ một con số cho 30 khu vực, thật ra **hợp với batch**. Đừng dựng API chỉ vì nó nghe hiện đại.

### Training-serving skew

Đây là khi feature lúc train và lúc chạy thật được tính khác nhau, nên model nhận đầu vào lạ mà không ai biết. Nguyên nhân thường là **hai đoạn code cùng tính một thứ**.

Lab đang có mầm bệnh này: `add_features` trong `data.py` tính `hour` và `day_of_week` một kiểu, còn `api.py` tự tính lại một kiểu khác. Hiện hai nơi ra cùng kết quả. Nhưng nếu client gửi giờ UTC trong khi dữ liệu train là giờ New York thì `hour` sẽ lệch, và API vẫn trả 200. Cách chữa là dùng chung một hàm.

### Bỏ qua bước đã làm, và cái bẫy của nó

Orchestrator có thể **cache**: đầu vào không đổi thì bỏ qua bước, dùng lại kết quả cũ. Chạy lại sau khi hỏng ở bước cuối sẽ nhanh hơn nhiều.

Bẫy nằm ở chữ "không đổi". Nếu cache chỉ nhìn **đường dẫn** `data/trips.parquet` thì khi nội dung bên trong đổi mà tên giữ nguyên, nó vẫn tưởng là như cũ. Pipeline chạy xanh, rất nhanh, và train trên dữ liệu cũ.

Cách chữa: đưa **mã băm của nội dung** vào đầu vào của bước. Nội dung đổi thì mã băm đổi, cache tự hết hiệu lực. Mỗi lần chạy cũng nên ghi kết quả vào folder riêng, để lần sau không đè lên lần trước.

Prefect [mặc định tắt](https://www.prefect.io/docs/v3/concepts/caching) việc lưu kết quả nên bạn chưa gặp bẫy này. Bạn sẽ gặp khi bật lưu kết quả và chọn chính sách `INPUTS`, vì khi đó khóa cache chỉ tính từ giá trị tham số, mà tham số ở đây là một đường dẫn.

## 6. Công nghệ trong bài

### Prefect: thêm vài dòng vào hàm Python

**Chữa nỗi đau:** script đêm hỏng ở bước 3 mà sáng ra không biết, và phải chạy lại từ bước 1.

Gắn `@flow` cho cả pipeline và `@task` cho từng bước. Từ đó mỗi bước có trạng thái, log, thời gian và luật thử lại riêng.

| Phần | Vai trò |
| --- | --- |
| **Server** | Giữ lịch sử, lịch chạy và giao diện |
| **Tiến trình chạy flow** | Nơi code thật sự chạy |
| **`serve()`** | Biến một tiến trình thành nơi nhận lịch. Tắt tiến trình là không còn gì chạy |
| **Work pool và worker** | Cho nhiều flow chạy trên nhiều máy, dùng khi `serve()` không còn đủ |

**Hai bẫy hay gặp:**

- Giao diện trống dù pipeline đã chạy: code đang không trỏ vào server của bạn. Kiểm tra `PREFECT_API_URL`.
- Lịch 2 giờ sáng chạy sai giờ: chưa khai báo múi giờ.

### Prefect, Airflow, hay cron?

| Tình huống | Chọn |
| --- | --- |
| Một script, một máy, hỏng thì chạy lại tay cũng được | cron |
| Vài pipeline Python, cần retry và lịch sử | Prefect |
| Công ty đã có Airflow, hàng trăm pipeline, nhiều đội | Airflow |

Với một pipeline và một người, cron vẫn là câu trả lời chấp nhận được. Nói ra được điều đó khi phỏng vấn thì tốt hơn là khen công cụ.

### Hàm thuần: vì sao gate phải dễ test

Hàm quyết định của gate chỉ nhận con số và trả về đồng ý hay từ chối, không gọi mạng, không đọc file. Nhờ vậy bạn test được mọi trường hợp trong tích tắc: chưa có champion, thắng rõ, thắng quá ít, thua champion, thua baseline. Phần quan trọng nhất của pipeline phải là phần được test kỹ nhất.

### Parquet: định dạng cho kết quả batch

Parquet lưu theo cột, có sẵn kiểu dữ liệu và nén tốt. Phần mục lục của file nằm ở **cuối**, nên file bị cắt cụt thì mở ra báo lỗi ngay. CSV thường bị cắt thì vẫn đọc được và im lặng thiếu dòng.

## Tự kiểm tra

1. Gate từ chối model. Pipeline nên báo thất bại hay thành công?
2. Vì sao file tải dở lại nguy hiểm hơn là không có file?
3. Vì sao phải chấm lại champion thay vì dùng điểm đã lưu?
4. Kể một bước không idempotent và cách sửa.
5. Retry ngay lập tức, không chờ, gây hại gì?
6. Dữ liệu đã thay mà pipeline chạy xong trong 2 giây. Bạn nghi điều gì?
7. MAE của model mới là `NaN`. Gate của bạn đồng ý hay từ chối?

<details>
<summary>Đáp án</summary>

1. Pipeline chạy đúng, nên không phải lỗi kỹ thuật và không được retry. Nhưng phải ghi rõ "không đổi model" và báo cho người biết.
2. Lần sau code thấy file đã có nên dùng luôn, và train trên dữ liệu thiếu.
3. Điểm cũ tính trên tập test khác nên không so được.
4. Thêm dòng dự đoán bằng `INSERT`. Sửa thành ghi đè theo khóa ngày và khu vực.
5. Dồn thêm tải vào server đang yếu, làm nó càng khó hồi phục.
6. Cache dùng lại kết quả cũ vì chỉ so đường dẫn, không so nội dung.
7. Phải từ chối. Nếu đồng ý thì điều kiện đang viết theo kiểu "từ chối khi tệ hơn".

</details>

---

[Ngày 5](README.md) · [Tiếp: trắc nghiệm trên web →](README.md#trắc-nghiệm-và-thực-hành-trên-web)
