# Ngày 4: Thí nghiệm, registry, dữ liệu

Phần 2: MLOps · Tick tiến độ ở [issue #4](https://github.com/cuongpluss11/AI-OPS-LAB/issues/4)

**Mục tiêu:** Mọi con số đều truy ngược được về code, tham số và dữ liệu.

## Đọc và làm theo thứ tự

| | File | Nội dung |
|---|---|---|
| 1 | [Lý thuyết](1-theory.md) | Hiểu bản chất, tính tay ví dụ, tự kiểm tra |
| 2 | [Thực hành](2-practice.md) | Từng bước: yêu cầu giao cho AI, cách kiểm tra, điều phải giải thích được |

## Phần lõi

- Ghi tham số, metric, model và commit SHA vào MLflow. So sánh 3 cấu hình trên cùng tập test.
- Đăng ký model tốt nhất với alias `champion`, API nạp model qua alias.
- Kiểm tra bảng chuyến đi và bảng feature bằng Pandera.

## Phá, đo, giải thích

- **Phá:** Trỏ `champion` vào một model kém, rồi khôi phục mà không deploy lại code. Sau đó xóa một cột trong file thô, pipeline phải dừng trước khi train.
- **Đo**, ghi vào `docs/metrics.md`: MAE của 3 cấu hình, chênh lệch MAE giữa hai lần `dvc repro`.
- **Giải thích** trong `notes/day-04.md`: Vì sao chia dữ liệu theo thời gian, không chia ngẫu nhiên?

## Phần mở rộng

- Version dữ liệu và các bước train bằng DVC.
- Viết model card theo template.

## Tra cứu thêm

- [MLOps Zoomcamp 2: Experiment tracking](https://github.com/DataTalksClub/mlops-zoomcamp/tree/main/02-experiment-tracking)
- [DVC: Get Started](https://doc.dvc.org/start)
- [Pandera docs](https://pandera.readthedocs.io/)

---

[← Ngày 3](../day-03/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 5 →](../day-05/README.md)
