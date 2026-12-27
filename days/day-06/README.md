# Ngày 6: SLO, canary, shadow

Phần 2: MLOps · Tick tiến độ ở [issue #6](https://github.com/cuongpluss11/AI-OPS-LAB/issues/6)

**Mục tiêu:** Đưa model mới ra thật mà không đánh cược toàn bộ traffic.

## Đọc và làm theo thứ tự

| | File | Nội dung |
|---|---|---|
| 1 | [Lý thuyết](1-theory.md) | Hiểu bản chất, tính tay ví dụ, tự kiểm tra |
| 2 | [Thực hành](2-practice.md) | Từng bước: yêu cầu giao cho AI, cách kiểm tra, điều phải giải thích được |

## Phần lõi

- Định nghĩa SLO cho độ trễ và tỷ lệ lỗi.
- Chia 10% traffic cho model mới, metric có nhãn phiên bản.
- Viết quy tắc dừng canary dựa trên error budget.

## Phá, đo, giải thích

- **Phá:** Cho phiên bản canary trả lỗi 20% số request rồi dừng nó.
- **Đo**, ghi vào `docs/metrics.md`: p95 và tỷ lệ lỗi của từng phiên bản, thời gian từ lúc lỗi tới lúc dừng.
- **Giải thích** trong `notes/day-06.md`: Canary khác blue-green ở đâu? Khi nào chọn batch?

## Phần mở rộng

- Chạy shadow: gọi model mới, ghi lại kết quả nhưng không trả cho người dùng.
- So sánh batch, online và blue-green trong nửa trang.

## Tra cứu thêm

- [MLOps Zoomcamp 4: Deployment](https://github.com/DataTalksClub/mlops-zoomcamp/tree/main/04-deployment)
- [DevOps Peach: SLO và error budget](https://devopsforpeach.dev/#sre-slo-error-budgets)

---

[← Ngày 5](../day-05/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 7 →](../day-07/README.md)
