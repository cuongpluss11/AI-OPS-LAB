# Project 1: ML Platform

Dự báo doanh số từng cửa hàng, tự train lại khi dữ liệu thay đổi.

**Dữ liệu gợi ý:** [Rossmann Store Sales](https://www.kaggle.com/c/rossmann-store-sales). Dữ liệu có thứ tự thời gian, nên bạn phát lại từng tuần để tạo drift và train lại như thật. Muốn làm bài toán phân loại thì chọn churn.

**Trước khi viết code:** điền [bảng thiết kế](../docs/case-study-sagemaker.md#bảng-thiết-kế-cho-hệ-thống-của-bạn) cho project này.

## Yêu cầu

- [ ] `make train` chạy từ bản clone sạch, dữ liệu có version bằng DVC.
- [ ] Baseline đơn giản, ít nhất 2 model, tất cả nằm trong MLflow. Có model card.
- [ ] Pipeline Prefect có kiểm tra dữ liệu, retry và lịch chạy.
- [ ] API online và job batch dùng chung code tạo feature.
- [ ] CI/CD, canary và rollback.
- [ ] Prometheus, Grafana, Evidently, alert drift.
- [ ] Gate champion và challenger trước khi đổi model.

## Nghiệm thu

1. Phát lại dữ liệu có drift, alert bắn trong 5 phút.
2. Pipeline tự train lại, model kém bị chặn, model tốt được đưa lên.
3. Canary lỗi thì tự quay lại bản cũ.
4. Cảnh báo chất lượng kêu giữa lúc deploy thì quay lại bản cũ, không train lại.
5. Rubric từ 8/16.

## Muốn đi xa hơn

Chọn một: Terraform cho toàn bộ hạ tầng, A/B test, hoặc feature store.

## Mẫu dòng CV

> Xây hệ thống dự báo doanh số cho [số] cửa hàng với pipeline tự train lại (Prefect, MLflow, DVC). Giảm MAE [x]% so với baseline, phát hiện drift trong [y] phút, rollback trong [z] phút.
