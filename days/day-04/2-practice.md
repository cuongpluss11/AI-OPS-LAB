# Thực hành Ngày 4: Con số đẹp hôm qua, hôm nay không làm lại được

Phần 2: MLOps · Project: [Dự báo nhu cầu taxi](../../labs/ml-platform/README.md) · Khoảng 3 giờ, theo ước lượng · Làm sau [lý thuyết](1-theory.md) và [trắc nghiệm](README.md#trắc-nghiệm-và-thực-hành-trên-web)

**Nỗi đau:** Tuần trước bạn báo cáo MAE 3,46. Hôm nay sếp hỏi: "Model nào, dữ liệu nào, tham số gì?" Bạn mở máy ra và chỉ thấy đúng một file `model.joblib`.

Ghi mọi con số vào `notes/pains.md` của project, mỗi ngày một mục. Đây là chất liệu để đi phỏng vấn.

## 1. Làm cách dễ nhất

Trong `labs/ml-platform`, chạy `make setup` và `make train`. Rồi **sửa thẳng** trong `train.py` và chạy lại, lần lượt với từng cấu hình:

| Lần | Tham số của model |
|---|---|
| 1 | Giữ nguyên |
| 2 | `max_leaf_nodes=7` |
| 3 | `max_iter=300, learning_rate=0.05` |
| 4 | Tự bạn nghĩ ra một cấu hình |

Không ghi chép gì cả.

## 2. Để nó đau

Nghỉ ít nhất một tiếng, hoặc để sang hôm sau. Rồi trả lời mà không train lại:

1. File `model.joblib` hiện tại là của lần nào?
2. Lần tốt nhất có MAE bao nhiêu, tham số gì?
3. Đưa lại đúng model của lần 3 vào chạy trong 2 phút. Được không?

Thử thêm một cú đau âm thầm: sửa vài nghìn dòng trong bản sao dữ liệu thành khu vực `999` rồi train. Có lỗi nào hiện ra không?

## 3. Chữa

**Giao cho AI:**

> Sửa `demand.train` để ghi mỗi lần chạy vào MLflow: tham số, tháng dữ liệu, mã băm từng file, commit SHA, có thay đổi chưa commit hay không, MAE của model và baseline, và model. Nhận tham số từ dòng lệnh. Viết lệnh đăng ký model và dời alias `champion`. API nạp model qua alias và báo version ở `/health`. Thêm schema Pandera kiểm tra dữ liệu trước khi train.

Chạy server bằng `uv run mlflow server --backend-store-uri sqlite:///mlflow.db --port 5000`.

## 4. Phá lại

Train lại bốn cấu hình qua MLflow, rồi trả lời lại ba câu ở bước 2. Đưa lại dữ liệu có khu vực `999`.

| | Trước | Sau |
|---|---|---|
| Biết model đang chạy là lần nào | | |
| Thời gian đưa lại model của lần 3 | | |
| Dữ liệu hỏng bị chặn ở đâu | | |

## Rút ra

**Giải thích được:** vì sao phải ghi cả "có thay đổi chưa commit"?

<details>
<summary>Đáp án, xem sau khi đã tự trả lời</summary>

Nếu bạn sửa code mà chưa commit, commit SHA vẫn là bản cũ. Người khác lấy đúng SHA đó về sẽ ra kết quả khác, và không hiểu vì sao.

</details>

**Thứ nó thay thế:** tên file kiểu `model_final_v2_that.joblib`.

## Đi xa hơn

- Chia dữ liệu ngẫu nhiên thay vì theo thời gian rồi xem MAE. Con số đẹp hơn có đáng tin không?
- Quản lý phiên bản dữ liệu bằng DVC.
- Làm hỏng 1% số dòng, rồi 40%. Trường hợp đầu phải train tiếp và để dòng hỏng trong `quarantine/`. Trường hợp sau phải dừng hẳn. Ngưỡng của bạn là bao nhiêu, và vì sao?

## Hay kẹt

| Thấy | Thường là do |
|---|---|
| Dời alias mà API vẫn dùng model cũ | API nạp model lúc khởi động. Khởi động lại |
| API không thấy `demand@champion` | Thiếu biến `MLFLOW_TRACKING_URI` |

---

[← Lý thuyết](1-theory.md) · [Ngày 4](README.md) · [Ngày 5 →](../day-05/README.md)
