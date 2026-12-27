# Ngày 6: SLO, canary, shadow

Phần 2: MLOps · Tick tiến độ ở [issue #6](https://github.com/cuongpluss11/AI-OPS-LAB/issues/6)

**Mục tiêu:** Đưa model mới ra thật mà không đánh cược toàn bộ traffic.

## Lý thuyết

Đọc [lý thuyết](1-theory.md), khoảng 1 giờ. Đóng bài lại, tự trả lời phần **Tự kiểm tra** ở cuối.

## Trắc nghiệm và thực hành trên web

Làm thẳng trên trình duyệt, không cần cài gì. Phần này cần đăng nhập.

| Bài | Nội dung | Đọc | Làm |
|---|---|---|---|
| SLI, SLO và error budget | Đặt mục tiêu và tính phần được phép hỏng | [Bài đọc](https://devopsforpeach.dev/learn/sre/slo-error-budgets/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#sre-slo-error-budgets) |
| Phát hành an toàn | Bài đầu: canary dừng theo SLO | [Bài đọc](https://devopsforpeach.dev/learn/sre/release-toil/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#sre-release-toil) |

**Sửa máy hỏng:** mỗi bài là một máy Linux chạy ngay trong trình duyệt.

- [latency-hunt](https://devopsforpeach.dev/challenges/latency-hunt/): Tìm endpoint lỗi trong access log, tính tỷ lệ lỗi.

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- Trả lời được bằng lời của mình: *Canary khác blue-green ở đâu? Khi nào chọn batch?*

## Làm trên repo, không bắt buộc

Phần này chạy trên máy bạn. Để dành tới khi project cần. Cách làm từng bước: [thực hành](2-practice.md).

<details>
<summary>Danh sách việc</summary>

**Phần lõi**

- Định nghĩa SLO cho độ trễ và tỷ lệ lỗi.
- Chia 10% traffic cho model mới, metric có nhãn phiên bản.
- Viết quy tắc dừng canary dựa trên error budget.

**Phá và đo**

- **Phá:** Cho phiên bản canary trả lỗi 20% số request rồi dừng nó.
- **Đo**, ghi vào `docs/metrics.md`: p95 và tỷ lệ lỗi của từng phiên bản, thời gian từ lúc lỗi tới lúc dừng.

**Mở rộng**

- Chạy shadow: gọi model mới, ghi lại kết quả nhưng không trả cho người dùng.
- So sánh batch, online và blue-green trong nửa trang.

</details>

## Tra cứu thêm

- [MLOps Zoomcamp 4: Deployment](https://github.com/DataTalksClub/mlops-zoomcamp/tree/main/04-deployment)

---

[← Ngày 5](../day-05/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 7 →](../day-07/README.md)
