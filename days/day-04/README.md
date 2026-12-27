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

## Thực hành trong project

**Nỗi đau: Con số đẹp hôm qua, hôm nay không làm lại được.** Tuần trước bạn báo cáo MAE 3,46. Hôm nay sếp hỏi: "Model nào, dữ liệu nào, tham số gì?" Bạn mở máy ra và chỉ thấy đúng một file `model.joblib`.

[Làm bài này](2-practice.md) trong project [Dự báo nhu cầu taxi](../../labs/ml-platform/README.md), khoảng 3 giờ:

1. Làm theo cách dễ nhất.
2. Để nó hỏng và ghi lại con số.
3. Chữa, hiểu vì sao cách chữa có tác dụng.
4. Phá lại đúng kiểu cũ, so trước với sau.

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- `notes/pains.md` có số trước và sau của nỗi đau hôm nay.
- Trả lời được bằng lời của mình: *Vì sao chia dữ liệu theo thời gian, không chia ngẫu nhiên?*

## Tra cứu thêm

- [MLOps Zoomcamp 2: Experiment tracking](https://github.com/DataTalksClub/mlops-zoomcamp/tree/main/02-experiment-tracking)
- [DVC: Get Started](https://doc.dvc.org/start)
- [Pandera docs](https://pandera.readthedocs.io/)

---

[← Ngày 3](../day-03/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 5 →](../day-05/README.md)
