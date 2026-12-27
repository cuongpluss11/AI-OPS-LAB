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

## Thực hành trong project

**Nỗi đau: Đổi model cho tất cả mọi người cùng một lúc.** Model mới qua hết bài kiểm tra. Bạn bật cho 100% người dùng. Nó lỗi 20% số request, và mọi người dùng đều là chuột bạch.

[Làm bài này](2-practice.md) trong project [Dự báo nhu cầu taxi](../../labs/ml-platform/README.md), khoảng 3 giờ:

1. Làm theo cách dễ nhất.
2. Để nó hỏng và ghi lại con số.
3. Chữa, hiểu vì sao cách chữa có tác dụng.
4. Phá lại đúng kiểu cũ, so trước với sau.

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- `notes/pains.md` có số trước và sau của nỗi đau hôm nay.
- Trả lời được bằng lời của mình: *Canary khác blue-green ở đâu? Khi nào chọn batch?*

## Tra cứu thêm

- [MLOps Zoomcamp 4: Deployment](https://github.com/DataTalksClub/mlops-zoomcamp/tree/main/04-deployment)

---

[← Ngày 5](../day-05/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 7 →](../day-07/README.md)
