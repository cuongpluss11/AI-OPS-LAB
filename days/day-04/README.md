# Ngày 4: Thí nghiệm, registry, dữ liệu

Phần 2: MLOps · Tick tiến độ ở [issue #4](https://github.com/cuongpluss11/AI-OPS-LAB/issues/4)

**Mục tiêu:** Mọi con số đều truy ngược được về code, tham số và dữ liệu.

## Lý thuyết

Đọc [lý thuyết](1-theory.md), khoảng 1 giờ. Đóng bài lại, tự trả lời phần **Tự kiểm tra** ở cuối.

## Trắc nghiệm và thực hành trên web

Làm thẳng trên trình duyệt, không cần cài gì. Phần này cần đăng nhập, riêng [AIOps Peach](https://aiops.devopsforpeach.dev/) còn phải gửi yêu cầu và chờ duyệt. Chưa được duyệt thì vẫn mở được cột Đọc.

| Bài | Nội dung | Đọc | Làm |
|---|---|---|---|
| Nguyên tắc MLOps | Làm lại được, truy vết dữ liệu | [Bài đọc](https://aiops.devopsforpeach.dev/learn/deep-learning-mlops/mlops-principles/) | [Trắc nghiệm, thực hành](https://aiops.devopsforpeach.dev/#deep-learning-mlops-mlops-principles) |
| MLflow cơ bản | Ghi run, đọc giao diện, model registry | [Bài đọc](https://aiops.devopsforpeach.dev/learn/deep-learning-mlops/mlflow-basics/) | [Trắc nghiệm, thực hành](https://aiops.devopsforpeach.dev/#deep-learning-mlops-mlflow-basics) |

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- Trả lời được bằng lời của mình: *Vì sao chia dữ liệu theo thời gian, không chia ngẫu nhiên?*

## Làm trên repo, không bắt buộc

Phần này chạy trên máy bạn. Để dành tới khi project cần. Cách làm từng bước: [thực hành](2-practice.md).

<details>
<summary>Danh sách việc</summary>

**Phần lõi**

- Ghi tham số, metric, model và commit SHA vào MLflow. So sánh 3 cấu hình trên cùng tập test.
- Đăng ký model tốt nhất với alias `champion`, API nạp model qua alias.
- Kiểm tra bảng chuyến đi và bảng feature bằng Pandera.

**Phá và đo**

- **Phá:** Trỏ `champion` vào một model kém, rồi khôi phục mà không deploy lại code. Sau đó xóa một cột trong file thô, pipeline phải dừng trước khi train.
- **Đo**, ghi vào `docs/metrics.md`: MAE của 3 cấu hình, chênh lệch MAE giữa hai lần `dvc repro`.

**Mở rộng**

- Version dữ liệu và các bước train bằng DVC.
- Viết model card theo template.

</details>

## Tra cứu thêm

- [MLOps Zoomcamp 2: Experiment tracking](https://github.com/DataTalksClub/mlops-zoomcamp/tree/main/02-experiment-tracking)
- [DVC: Get Started](https://doc.dvc.org/start)
- [Pandera docs](https://pandera.readthedocs.io/)

---

[← Ngày 3](../day-03/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 5 →](../day-05/README.md)
