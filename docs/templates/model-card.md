# Model Card: Churn Predictor v1.4

## Mục đích
Dự đoán khách hàng có khả năng rời bỏ trong 30 ngày.

## Dữ liệu
- Nguồn: ...
- Khoảng thời gian: ...
- Số dòng: ...
- Feature: ...
- Loại trừ: PII, leakage.

## Model
- Loại: LightGBM
- Hyperparameter: ...
- Training date: ...
- Artifact: ...

## Metrics
| Metric | Validation | Test |
|---|---|---|
| AUC | 0.84 | 0.82 |
| Precision@10% | 0.61 | 0.59 |
| Recall@10% | 0.48 | 0.46 |

## Hạn chế
- Không dùng cho khách hàng < 30 ngày.
- Có thể bias với nhóm tuổi > 60.
- Cần review hàng quý.

## Cách dùng
- Batch scoring hàng ngày.
- Không dùng cho quyết định tự động từ chối dịch vụ.

## Monitoring
- Drift: PSI < 0.15.
- Performance: AUC rolling 30 ngày.
- Alert: Slack #ml-alerts.
