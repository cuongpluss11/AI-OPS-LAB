# REST API trước khi học FastAPI

Phần 1: Nền tảng Ops · Sau [Ops là gì?](0-ops.md), trước [lý thuyết cốt lõi Ngày 1](2-theory.md)

REST là một cách tổ chức API trên HTTP: **URL chỉ ra thứ cần thao tác, method nói làm gì với nó, mã trạng thái báo kết quả**. FastAPI chỉ là công cụ viết ra API như vậy bằng Python. Đọc và làm bài tập mất khoảng 1 giờ, theo ước lượng.

## 1. Một request và một response

Client gửi request:

```http
POST /predict HTTP/1.1
Host: localhost:8000
Content-Type: application/json

{"zone_id": 74, "pickup_hour": "2020-02-28T18:00:00", "lag_24h": 60, "lag_168h": 55}
```

Server trả response:

```http
HTTP/1.1 200 OK
Content-Type: application/json

{"trips": 62.5}
```

| Phần | Ví dụ | Trả lời câu hỏi |
|---|---|---|
| Method | `POST` | Làm gì? |
| Đường dẫn | `/predict` | Với cái gì? |
| Header | `Content-Type: application/json` | Thông tin đi kèm: định dạng, xác thực, mã request |
| Body | `{"zone_id": 74, ...}` | Dữ liệu gửi đi |
| Mã trạng thái | `200` | Kết quả ra sao? |

## 2. Resource và URL

**Resource** là thứ mà API quản lý, như đơn hàng hay người dùng. Mỗi resource có một URL. URL dùng danh từ, còn hành động để cho method.

| Nên | Không nên |
|---|---|
| `GET /orders` | `GET /getAllOrders` |
| `POST /orders` | `POST /createOrder` |
| `GET /orders/42` | `GET /order?action=view&id=42` |
| `GET /users/7/orders` | `GET /getOrdersOfUser/7` |

Dữ liệu có thể nằm ở ba chỗ:

| Chỗ | Dùng để | Ví dụ |
|---|---|---|
| Path | Chỉ đúng một resource | `/orders/42` |
| Query | Lọc, sắp xếp, phân trang | `/orders?status=paid&page=2` |
| Body | Gửi nội dung để tạo hoặc sửa | `{"status": "paid"}` |

Không để mật khẩu hay API key trong URL, vì URL thường bị ghi vào log. Hãy để chúng trong header `Authorization`.

## 3. Method

| Method | Việc | Ví dụ | Safe | Idempotent |
|---|---|---|---|---|
| GET | Đọc | `GET /orders/42` | Có | Có |
| POST | Tạo mới, hoặc chạy một xử lý | `POST /orders` | Không | Không |
| PUT | Thay toàn bộ | `PUT /orders/42` | Không | Có |
| PATCH | Sửa một phần | `PATCH /orders/42` | Không | Không đảm bảo |
| DELETE | Xóa | `DELETE /orders/42` | Không | Có |

- **Safe:** chỉ đọc, không làm thay đổi dữ liệu.
- **Idempotent:** gọi một lần hay nhiều lần thì server vẫn ở cùng một trạng thái. Xóa đơn 42 lần thứ hai có thể nhận 404, nhưng kết quả vẫn là đơn 42 không còn.

Idempotent quan trọng khi mạng lỗi. Client gửi request, chờ mãi không thấy trả lời, và không biết server đã xử lý chưa. Với PUT hay DELETE thì cứ gửi lại. Với `POST /orders` thì gửi lại có thể tạo hai đơn. Cách xử lý thường gặp là client gửi kèm một mã riêng, gọi là idempotency key, để server nhận ra request lặp.

Bảng này theo [tài liệu MDN về HTTP method](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods).

## 4. Mã trạng thái

Chữ số đầu đã nói lên nhiều điều: 2xx là thành công, 3xx là chuyển hướng hoặc dùng lại bản đã có, 4xx là request sai, 5xx là server hỏng.

| Mã | Khi nào |
|---|---|
| 200 OK | Thành công, có dữ liệu trả về |
| 201 Created | Đã tạo mới, thường kèm header `Location` trỏ tới resource đó |
| 204 No Content | Thành công, không có gì để trả về, hay dùng cho DELETE |
| 400 Bad Request | Request sai định dạng |
| 401 Unauthorized | Chưa xác thực: server chưa biết bạn là ai |
| 403 Forbidden | Biết bạn là ai, nhưng bạn không có quyền |
| 404 Not Found | Không có resource này |
| 405 Method Not Allowed | URL đúng nhưng sai method |
| 409 Conflict | Xung đột với trạng thái hiện tại, ví dụ email đã được đăng ký |
| 422 Unprocessable Content | Đọc được JSON nhưng giá trị không hợp lệ. FastAPI dùng mã này khi kiểm tra dữ liệu |
| 429 Too Many Requests | Gọi quá nhiều |
| 500 Internal Server Error | Code của server bị lỗi |
| 503 Service Unavailable | Server tạm thời chưa phục vụ được |

Lỗi hay mắc nhất là trả `200` kèm `{"error": "..."}`. Khi đó metric đếm request ấy là thành công, và cảnh báo không bao giờ kêu.

## 5. Stateless

Mỗi request phải mang đủ thông tin để server xử lý, server không dựa vào request trước đó để hiểu request này. Đơn hàng vẫn nằm trong database, chỉ là server không nhớ "client này đang ở bước nào" trong bộ nhớ riêng.

Nhờ vậy, chạy ba bản của API thì bản nào nhận request cũng được, và tắt một bản không làm hỏng phiên của ai. Ngày 3 và ngày 6 dùng tới tính chất này khi deploy và canary.

## 6. `/predict` có phải REST không?

Không hẳn. `/predict` là một hành động, và nó không tạo resource nào. API phục vụ model thường viết như vậy và điều đó chấp nhận được.

Dùng POST ở đây vì cần gửi dữ liệu có cấu trúc trong body, trong khi GET không nên có body. Dù vậy, API này vẫn theo các quy ước còn lại: JSON, mã trạng thái đúng nghĩa và stateless.

## 7. Bài tập với `curl`

`-i` để xem cả header, `-X` để chọn method, `-H` để thêm header, `-d` để gửi body.

**Phần A: đọc một API REST thật.** API của GitHub cho đọc dữ liệu công khai mà không cần đăng nhập.

```bash
curl -i https://api.github.com/repos/cuongpluss11/AI-OPS-LAB
curl "https://api.github.com/repos/cuongpluss11/AI-OPS-LAB/issues?state=open&per_page=2&page=1"
```

1. Tìm mã trạng thái và `Content-Type` ở kết quả đầu tiên.
2. Trong URL thứ hai, đâu là resource, đâu là phần lọc và phân trang?
3. Đổi `page=1` thành `page=2`. Số của các issue đổi thế nào?

**Phần B: gọi API của lab.** Chạy `make train` nếu chưa có model, rồi `make serve`. Mở terminal thứ hai. Đoán mã trạng thái **trước** khi chạy từng lệnh:

```bash
# 1
curl -i http://localhost:8000/health

# 2
curl -i http://localhost:8000/predict

# 3
curl -i http://localhost:8000/khong-co

# 4
curl -i -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"zone_id": 74, "pickup_hour": "2020-02-28T18:00:00", "lag_24h": 60, "lag_168h": 55}'

# 5
curl -i -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"zone_id": 74, "pickup_hour": "2020-02-28T18:00:00", "lag_24h": -1, "lag_168h": 55}'
```

<details>
<summary>Đáp án phần B</summary>

| Lệnh | Mã | Vì sao |
|---|---|---|
| 1 | 200 | Trả `{"status":"ok"}` |
| 2 | 405 | `curl` mặc định dùng GET, còn `/predict` chỉ nhận POST. Header `allow: POST` cho biết điều đó |
| 3 | 404 | Không có đường dẫn này |
| 4 | 200 | Trả số chuyến dự đoán, khoảng 62,5 |
| 5 | 422 | `lag_24h` phải từ 0 trở lên. Phần `loc` trong body chỉ đúng trường bị sai |

</details>

**Phần C: tự thiết kế trên giấy.** Viết method, URL và mã trạng thái khi thành công cho một API quản lý đơn hàng: xem các đơn đã thanh toán, xem đơn 42, tạo đơn, đổi địa chỉ giao của đơn 42, xóa đơn 42.

<details>
<summary>Đáp án phần C</summary>

| Việc | Request | Mã |
|---|---|---|
| Xem các đơn đã thanh toán | `GET /orders?status=paid` | 200 |
| Xem đơn 42 | `GET /orders/42` | 200 |
| Tạo đơn | `POST /orders` | 201 |
| Đổi địa chỉ giao | `PATCH /orders/42` | 200 |
| Xóa đơn 42 | `DELETE /orders/42` | 204 |

</details>

## 8. Từ REST sang FastAPI

Mỗi ý ở trên ứng với một dòng code. Mở `labs/ml-platform/src/demand/api.py` và tìm các dòng có dấu ✓:

| REST | FastAPI | Có trong lab |
|---|---|---|
| `GET /health` | `@app.get("/health")` | ✓ |
| `POST /predict` | `@app.post("/predict")` | ✓ |
| Path `/orders/42` | `@app.get("/orders/{order_id}")` và tham số `order_id: int` | |
| Query `?status=paid` | Tham số hàm `status: str \| None = None` | |
| Body JSON | Tham số có kiểu là một class `BaseModel` | ✓ |
| Kiểm tra dữ liệu, trả 422 | `Field(ge=0)` | ✓ |
| Trả 201 | `@app.post("/orders", status_code=201)` | |
| Trả 404 | `raise HTTPException(status_code=404)` | |

## Tự kiểm tra

<details>
<summary>1. 401 khác 403 ở đâu?</summary>

401 là server chưa biết bạn là ai. 403 là đã biết, nhưng bạn không có quyền.

</details>

<details>
<summary>2. PUT khác PATCH ở đâu?</summary>

PUT thay toàn bộ resource bằng nội dung gửi lên. PATCH chỉ sửa những phần được gửi.

</details>

<details>
<summary>3. Gọi POST /orders bị timeout. Có nên tự động gửi lại không?</summary>

Không, trừ khi API hỗ trợ idempotency key. Đơn có thể đã được tạo, và gửi lại sẽ thành hai đơn.

</details>

<details>
<summary>4. Vì sao không nên trả 200 khi có lỗi?</summary>

Client, metric và cảnh báo đều nhìn mã trạng thái. Trả 200 thì tất cả coi như thành công.

</details>

Trả lời được cả bốn câu thì sang [lý thuyết cốt lõi](2-theory.md).

---

[Roadmap](../../ROADMAP.md) · [Lý thuyết cốt lõi →](2-theory.md) · [Thực hành Ngày 1](3-practice.md)
