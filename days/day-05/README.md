# Ngày 5: Pipeline và gate cho model

Phần 2: MLOps · Tick tiến độ ở [issue #5](https://github.com/cuongpluss11/AI-OPS-LAB/issues/5)

**Mục tiêu:** Một lệnh chạy hết pipeline, model kém không lọt qua.

## Lý thuyết

Đọc [lý thuyết](1-theory.md), khoảng 1 giờ. Đóng bài lại, tự trả lời phần **Tự kiểm tra** ở cuối.

## Trắc nghiệm và thực hành trên web

Làm thẳng trên trình duyệt, không cần cài gì. Phần này cần đăng nhập, riêng [AIOps Peach](https://aiops.devopsforpeach.dev/) còn phải gửi yêu cầu và chờ duyệt. Chưa được duyệt thì vẫn mở được cột Đọc.

| Bài | Nội dung | Đọc | Làm |
|---|---|---|---|
| Orchestration | Khi nào script không còn đủ | [Bài đọc](https://aiops.devopsforpeach.dev/learn/deep-learning-mlops/orchestration/) | [Trắc nghiệm, thực hành](https://aiops.devopsforpeach.dev/#deep-learning-mlops-orchestration) |
| Kiến thức ML cốt lõi | Ôn lại cách train và đánh giá model | [Bài đọc](https://aiops.devopsforpeach.dev/learn/deep-learning-mlops/machine-learning-core/) | [Trắc nghiệm, thực hành](https://aiops.devopsforpeach.dev/#deep-learning-mlops-machine-learning-core) |

**Sửa máy hỏng:** mỗi bài là một máy Linux chạy ngay trong trình duyệt.

- [pipeline-lies](https://devopsforpeach.dev/challenges/pipeline-lies/): Pipeline hỏng mà vẫn báo thành công.
- [tampered-tarball](https://devopsforpeach.dev/challenges/tampered-tarball/): Tìm file sai checksum rồi cài lại bản sạch.

## Thực hành trong project

**Nỗi đau: Máy tự train lúc nửa đêm và đưa model hỏng lên.** Bạn đặt lịch train lúc 2 giờ sáng cho rảnh tay. Sáng dậy, log toàn chữ OK. Tới trưa mới biết model đoán sai bét, vì dữ liệu đêm qua bị lệch.

[Làm bài này](2-practice.md) trong project [Dự báo nhu cầu taxi](../../labs/ml-platform/README.md), khoảng 3 đến 4 giờ:

1. Làm theo cách dễ nhất.
2. Để nó hỏng và ghi lại con số.
3. Chữa, hiểu vì sao cách chữa có tác dụng.
4. Phá lại đúng kiểu cũ, so trước với sau.

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- `notes/pains.md` có số trước và sau của nỗi đau hôm nay.
- Trả lời được bằng lời của mình: *Chạy lại một bước hai lần có làm sai kết quả không?*

## Tra cứu thêm

- [MLOps Zoomcamp 3: Orchestration](https://github.com/DataTalksClub/mlops-zoomcamp/tree/main/03-orchestration)
- [Prefect docs](https://docs.prefect.io/)

---

[← Ngày 4](../day-04/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 6 →](../day-06/README.md)
