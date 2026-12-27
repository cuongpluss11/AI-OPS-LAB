# Thực hành Ngày 4: Thí nghiệm, registry, dữ liệu

Phần 2: MLOps · Đọc [lý thuyết](1-theory.md) trước · Cách làm việc với AI: xem [ROADMAP](../../ROADMAP.md#học-với-ai-mà-vẫn-hiểu-bản-chất)

| Bước | Việc | Phần | Thời gian ước lượng |
| --- | --- | --- | --- |
| [1](#bước-1-ghi-thí-nghiệm-vào-mlflow) | Ghi thí nghiệm vào MLflow | Lõi | 60 phút |
| [2](#bước-2-registry-và-alias) | Registry và alias | Lõi | 60 phút |
| [3](#bước-3-kiểm-tra-dữ-liệu) | Kiểm tra dữ liệu | Lõi | 45 phút |
| [4](#bước-4-phá) | Phá | Lõi | 30 phút |
| [5](#bước-5-mở-rộng) | DVC, model card | Mở rộng | 90 phút |

## Bước 1: Ghi thí nghiệm vào MLflow

**Giao cho AI:**

> Trong `labs/ml-platform`, sửa `demand.train` để ghi vào MLflow: tham số model, danh sách tháng, mã băm SHA-256 của từng file dữ liệu, commit SHA, có thay đổi chưa commit hay không, MAE của model và baseline, và model kèm signature. Cho phép truyền `max_iter`, `learning_rate`, `max_leaf_nodes` từ dòng lệnh. Tracking URI lấy từ biến `MLFLOW_TRACKING_URI`. Không đổi kết quả của cấu hình mặc định.

Chạy server ở một terminal riêng:

```bash
cd labs/ml-platform
uv run mlflow server --backend-store-uri sqlite:///mlflow.db --port 5000
```

Registry cần lưu bằng database, nên mới có `sqlite:///mlflow.db`. File này đã nằm trong `.gitignore`.

Train ba cấu hình trong bảng ở bài lý thuyết. Mở http://localhost:5000, chọn cả ba run rồi bấm **Compare**.

**Kiểm tra:** cấu hình mặc định phải ra khoảng 3,52. Lệch thì tìm nguyên nhân trước khi làm tiếp.

**Phải giải thích được:** vì sao phải ghi cả việc "có thay đổi chưa commit"? Nếu thiếu nó thì commit SHA nói dối bạn trong trường hợp nào?

## Bước 2: Registry và alias

**Giao cho AI:**

> Viết lệnh `python -m demand.registry register <run_id>` và `python -m demand.registry promote <version>`, lệnh sau dời alias `champion` của model `demand`. In ra version cũ và mới. Sửa API: nếu có biến `MODEL_URI` thì nạp từ MLflow, không có thì nạp file như cũ. API phải cho biết đang dùng version nào, qua `/health` và qua một metric.

**Kiểm tra:**

1. Đăng ký cả ba model, promote bản tốt nhất.
2. Chạy API với `MODEL_URI=models:/demand@champion`, xem `/health` báo version nào.
3. Promote bản khác. Gọi `/health` ngay: vẫn là bản cũ. Khởi động lại API: thành bản mới.

**Lựa chọn cần cân nhắc:** registry đang ở máy bạn, còn API trên Cloud Run không thấy nó. Vì vậy bản trên cloud vẫn dùng model đóng trong image. Muốn cloud dùng alias thì phải đưa MLflow server và nơi chứa model lên mạng, có đăng nhập. Ghi lại sự khác nhau này, nó là câu trả lời hay khi phỏng vấn.

## Bước 3: Kiểm tra dữ liệu

**Giao cho AI:**

> Thêm `demand/schema.py` dùng Pandera. Schema cho bảng chuyến đi: đủ cột, đúng kiểu, `zone_id` từ 1 đến 265. Schema cho bảng feature: số chuyến và các lag không âm, không null, không trùng cặp khu vực và giờ, mỗi khu vực đủ mọi giờ. Kiểm tra ngay sau khi tải và ngay trước khi train. Báo hết lỗi trong một lần thay vì dừng ở lỗi đầu. Có test cho từng luật, mỗi test đưa vào dữ liệu hỏng đúng một kiểu.

**Kiểm tra:** dữ liệu thật tháng 1 và 2/2020 phải qua được. Nếu không qua, xem dữ liệu trước, đừng vội nới luật.

**Tự nghĩ:** luật nào nên làm dừng pipeline, luật nào chỉ nên cảnh báo?

## Bước 4: Phá

| Phá | Đoán trước | Đạt khi |
| --- | --- | --- |
| Promote model `max_leaf_nodes=7` | API có báo lỗi gì không? | Không lỗi gì cả, chỉ dự đoán kém hơn. Khôi phục bằng một lệnh promote và khởi động lại, không build lại |
| Copy file thô ra chỗ khác, xóa cột `PULocationID` | Hỏng ở bước nào? | Dừng trước khi train, lỗi nói rõ thiếu cột nào |
| Sửa vài `zone_id` thành 999 | Model có biết không? | Schema chặn. Tắt schema thì mọi thứ vẫn chạy êm, và đó mới là điều đáng sợ |

## Bước 5: Mở rộng

- **DVC:** đưa `data/raw` và ba bước tải, train, đánh giá vào `dvc.yaml`. Chạy `dvc repro` hai lần: lần hai phải bỏ qua hết. Ép chạy lại bằng `dvc repro -f` rồi so MAE. Cùng máy, cùng môi trường thì chênh lệch phải bằng 0.
- **Model card:** theo `docs/templates/model-card.md`. Phần quan trọng nhất là **khi nào không nên dùng**: model chỉ học hai tháng đầu 2020, chỉ 30 khu vực đông nhất, không biết ngày lễ.

## Ghi lại

Trong `docs/metrics.md`: MAE của ba cấu hình kèm run ID. Trong `notes/day-04.md`: vì sao chia dữ liệu theo thời gian, không chia ngẫu nhiên? Tự làm thí nghiệm chia ngẫu nhiên và ghi MAE ra để có bằng chứng.

## Lỗi hay gặp

| Thấy | Nguyên nhân thường gặp |
| --- | --- |
| API không tìm thấy `demand@champion` | Chưa promote, hoặc API thiếu `MLFLOW_TRACKING_URI` nên nhìn vào kho khác |
| Run hiện ra nhưng không có model | Bước ghi model bị lỗi. Đọc log của lệnh train |
| Nạp model báo khác phiên bản scikit-learn | Môi trường train khác môi trường chạy. Dùng chung `uv.lock` |
| Schema báo quá nhiều lỗi | Đếm theo loại lỗi trước, thường chỉ có một nguyên nhân |

---

[← Lý thuyết](1-theory.md) · [Ngày 4](README.md) · [Ngày 5 →](../day-05/README.md)
