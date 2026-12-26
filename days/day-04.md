# Ngày 4: Thí nghiệm, registry, dữ liệu

Phần 2: MLOps

**Mục tiêu:** Mọi con số đều truy ngược được về code, tham số và dữ liệu.

## Học (tối đa 1 giờ)

Đọc nguồn đầu tiên, các nguồn còn lại để tra cứu.

- [MLOps Zoomcamp 2: Experiment tracking](https://github.com/DataTalksClub/mlops-zoomcamp/tree/main/02-experiment-tracking)
- [DVC: Get Started](https://doc.dvc.org/start)
- [Pandera docs](https://pandera.readthedocs.io/)

## Thực hành: phần lõi

- [ ] Ghi tham số, metric, model và commit SHA vào MLflow. So sánh 3 cấu hình trên cùng tập test.
- [ ] Đăng ký model tốt nhất với alias `champion`, API nạp model qua alias.
- [ ] Kiểm tra bảng chuyến đi và bảng feature bằng Pandera.

## Thực hành: phần mở rộng

- [ ] Version dữ liệu và các bước train bằng DVC.
- [ ] Viết model card theo template.

## Phá, đo, giải thích

- [ ] **Phá:** Trỏ `champion` vào một model kém, rồi khôi phục mà không deploy lại code. Sau đó xóa một cột trong file thô, pipeline phải dừng trước khi train.
- [ ] **Đo**, ghi vào `docs/metrics.md`: MAE của 3 cấu hình, chênh lệch MAE giữa hai lần `dvc repro`.
- [ ] **Giải thích** trong `notes/day-04.md`: Vì sao chia dữ liệu theo thời gian, không chia ngẫu nhiên?

---

[← Ngày 3](day-03.md) · [Roadmap](../ROADMAP.md) · [Ngày 5 →](day-05.md)
