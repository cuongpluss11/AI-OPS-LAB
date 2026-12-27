# Ngày 7: Giám sát, drift, train lại

Phần 2: MLOps · Tick tiến độ ở [issue #7](https://github.com/cuongpluss11/AI-OPS-LAB/issues/7)

**Mục tiêu:** Biết model tệ đi trước khi người dùng báo.

## Lý thuyết

Đọc [lý thuyết](1-theory.md), khoảng 1 giờ. Đóng bài lại, tự trả lời phần **Tự kiểm tra** ở cuối.

## Trắc nghiệm và thực hành trên web

Làm thẳng trên trình duyệt, không cần cài gì. Phần này cần đăng nhập, riêng [AIOps Peach](https://aiops.devopsforpeach.dev/) còn phải gửi yêu cầu và chờ duyệt. Chưa được duyệt thì vẫn mở được cột Đọc.

| Bài | Nội dung | Đọc | Làm |
|---|---|---|---|
| Cảnh báo và SLO | Cảnh báo tốt, burn rate, runbook | [Bài đọc](https://devopsforpeach.dev/learn/observability/alerting-slo/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#observability-alerting-slo) |
| Công cụ MLOps | Đọc kỹ bài về giám sát drift | [Bài đọc](https://aiops.devopsforpeach.dev/learn/deep-learning-mlops/tool-landscape/) | [Trắc nghiệm, thực hành](https://aiops.devopsforpeach.dev/#deep-learning-mlops-tool-landscape) |

**Sửa máy hỏng:** mỗi bài là một máy Linux chạy ngay trong trình duyệt.

- [silent-alarm](https://devopsforpeach.dev/challenges/silent-alarm/): Cảnh báo ổ đĩa không bao giờ kêu.

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- Trả lời được bằng lời của mình: *Chưa có nhãn thật thì giám sát chất lượng model bằng gì?*

## Làm trên repo, không bắt buộc

Phần này chạy trên máy bạn. Để dành tới khi project cần. Cách làm từng bước: [thực hành](2-practice.md).

<details>
<summary>Danh sách việc</summary>

**Phần lõi**

- Dashboard Grafana: độ trễ, traffic, lỗi, mức bão hòa.
- So sánh feature của tháng mới với tập train bằng Evidently.
- Alert khi drift, và alert kích hoạt flow train lại.

**Phá và đo**

- **Phá:** Dùng dữ liệu tháng 4/2020. Số chuyến giảm khoảng 92% vì Covid, đây là drift thật.
- **Đo**, ghi vào `docs/metrics.md`: Thời gian từ lúc drift tới lúc alert, điểm rubric.

**Mở rộng**

- Tính MAE thật khi số chuyến thực tế về, trễ 24 giờ.
- Mỗi alert trỏ tới một mục trong runbook.
- Chấm `docs/rubric.md`.

**Gate của phần này**

- Dùng dữ liệu tháng 4/2020 thì alert bắn, model được train lại, model kém bị chặn. Rubric từ 8/16.

</details>

## Tra cứu thêm

- [MLOps Zoomcamp 5: Monitoring](https://github.com/DataTalksClub/mlops-zoomcamp/tree/main/05-monitoring)
- [Evidently docs](https://docs.evidentlyai.com/)

---

[← Ngày 6](../day-06/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 8 →](../day-08/README.md)
