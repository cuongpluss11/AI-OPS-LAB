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

## Thực hành trong project

**Nỗi đau: Mọi biểu đồ đều xanh, còn model thì đã hỏng.** Tháng 4/2020, New York phong tỏa. API dự báo taxi vẫn trả 200, vẫn nhanh, không một dòng lỗi. Nhưng con số dự báo đã sai từ nhiều tuần trước.

[Làm bài này](2-practice.md) trong project [Dự báo nhu cầu taxi](../../labs/ml-platform/README.md), khoảng 3 đến 4 giờ:

1. Làm theo cách dễ nhất.
2. Để nó hỏng và ghi lại con số.
3. Chữa, hiểu vì sao cách chữa có tác dụng.
4. Phá lại đúng kiểu cũ, so trước với sau.

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- `notes/pains.md` có số trước và sau của nỗi đau hôm nay.
- Trả lời được bằng lời của mình: *Chưa có nhãn thật thì giám sát chất lượng model bằng gì?*

## Tra cứu thêm

- [MLOps Zoomcamp 5: Monitoring](https://github.com/DataTalksClub/mlops-zoomcamp/tree/main/05-monitoring)
- [Đọc một hệ thống MLOps thật trên AWS](../../docs/case-study-sagemaker.md): cả Phần 2 ghép lại thành một vòng khép kín.
- [Evidently docs](https://docs.evidentlyai.com/)

---

[← Ngày 6](../day-06/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 8 →](../day-08/README.md)
