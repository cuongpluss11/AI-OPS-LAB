# Đọc một hệ thống MLOps thật: gợi ý sách trên AWS

Bài gốc: *MLOps Project: Cloud Deployment for DL Models*, AI VIET NAM (AIO2026), của Nguyễn Đăng Nhã, Tạ Hữu Anh Dương, Nguyễn Thái Ngọc và Đinh Quang Vinh. Code: [aws-e2e-mlops-pipeline](https://github.com/AIVIETNAM-AIO-NGUYENTHAINGOC/aws-e2e-mlops-pipeline). Trang này tóm ý bằng lời của repo, không chép lại bài.

**Khi nào đọc:** sau Ngày 7, khoảng 1 giờ theo ước lượng. Lúc đó bạn đã tự làm từng mảnh, nên đọc để xem một hệ thống hoàn chỉnh ghép chúng ra sao.

## Hệ thống làm gì

Model gợi ý 10 cuốn sách cho mỗi người dùng. Khi người đó mua sách, ứng dụng báo lại, và hệ thống biết gợi ý vừa rồi trúng hay trượt. Tỷ lệ trúng thấp thì tự quay lại bản cũ, hoặc tự train lại.

```text
dữ liệu mới → kiểm tra → feature → chọn tham số → train → chấm → gate → chờ người duyệt
                                                                          ↓
      train lại ← cảnh báo ← tỷ lệ trúng ← lượt mua ← người dùng ← deploy blue-green
```

## Mỗi mảnh học ở ngày nào

| Mảnh trong bài | Dịch vụ AWS | Trong lộ trình này | Học ở |
|---|---|---|---|
| Hạ tầng là file | CloudFormation | Terraform | [Ngày 3](../days/day-03/1-theory.md#5-terraform-hạ-tầng-là-file) |
| CI/CD không lưu key | GitHub Actions, OIDC | Giống hệt | [Ngày 3](../days/day-03/1-theory.md#4-github-đăng-nhập-cloud-bằng-cách-nào) |
| Cổng dữ liệu và khu cách ly | SageMaker Processing, S3 | Pandera, folder `quarantine/` | [Ngày 4](../days/day-04/1-theory.md#dòng-hỏng-bỏ-đi-cách-ly-hay-dừng-hẳn) |
| Kho model, người duyệt | SageMaker Model Registry | MLflow alias | [Ngày 5](../days/day-05/1-theory.md#gate-cho-qua-rồi-có-cần-người-duyệt-không) |
| Pipeline có cache | SageMaker Pipelines | Prefect | [Ngày 5](../days/day-05/1-theory.md#bỏ-qua-bước-đã-làm-và-cái-bẫy-của-nó) |
| Thời gian thử sau khi chuyển | SageMaker Endpoint | Caddy, Prometheus | [Ngày 6](../days/day-06/1-theory.md#thời-gian-thử-chuyển-xong-chưa-phải-là-xong) |
| Một cảnh báo, hai cách xử lý | CloudWatch, EventBridge, Lambda | Alertmanager, Prefect | [Ngày 7](../days/day-07/1-theory.md#cùng-một-cảnh-báo-hai-cách-xử-lý) |

## Bảng thiết kế cho hệ thống của bạn

Bài gốc kết thúc bằng một khung có thể mang sang bài toán khác. Dưới đây là khung đó, điền sẵn cho hai project trong lộ trình. Cột cuối để trống cho project tiếp theo của bạn. Điền xong trước khi viết dòng code đầu tiên.

| Thành phần | Dự báo taxi | Trợ lý tài liệu database | Project của bạn |
|---|---|---|---|
| Dữ liệu mới | Số chuyến của tháng mới | Tài liệu bản mới, câu hỏi thật của người dùng | |
| Cổng dữ liệu | Đủ cột, đủ giờ, `zone_id` hợp lệ | Có nguồn, có giấy phép, tách đoạn không rỗng | |
| Số đo trước khi phát hành | MAE so với baseline | Hit rate, MRR, độ trung thực | |
| Cổng chất lượng | Thắng cả champion lẫn baseline | Không thấp hơn ngưỡng trên golden set | |
| Tín hiệu lúc đang chạy | MAE khi có số chuyến thật, sau 24 giờ | Nút không thích, tỷ lệ từ chối trả lời | |
| Khi nào làm lại | Thua baseline, có đủ dữ liệu mới | Tài liệu đổi, câu bị chê tăng | |
| Đường lui | Dời alias về bản cũ | Quay lại prompt và index cũ | |

Ô nào không điền được là chỗ hệ thống còn hở.

## Ba điều nên nghi ngờ khi đọc

Bài là một bản minh họa gọn. Mang vào hệ thống thật thì cần nghĩ thêm:

- **Ngưỡng là của bài đó.** Các con số như 15% tỷ lệ trúng hay 3.000 lượt mua chỉ hợp với dữ liệu của họ. Học cách chọn, đừng chép con số.
- **Tỷ lệ trúng không đo được sập hay chậm.** Chính bài gốc khuyên thêm cảnh báo lỗi 5xx và độ trễ.
- **Người dùng chỉ thấy thứ được gợi ý.** Dữ liệu train lại vì vậy nghiêng về gợi ý cũ, gọi là **feedback loop**. Taxi không gặp chuyện này, vì dự báo không làm khách gọi xe nhiều lên.

## Chạy thật trên AWS, không bắt buộc

Repo của bài có bốn kịch bản: chạy pipeline lần đầu, bản mới hỏng và tự quay lại, người dùng đổi thói quen nên train lại, và CI/CD. Muốn xem mà **không cần tài khoản AWS** thì clone về rồi chạy `ruff check .` và `pytest`, theo README của họ.

**Chạy trên AWS thì tốn tiền.** Endpoint tính phí liên tục, kể cả khi không ai gọi, cho tới khi bạn xóa. Nếu vẫn muốn thử:

1. Đặt cảnh báo ngân sách trước.
2. Làm gọn trong một buổi.
3. Xong thì làm đủ [phần dọn dẹp](https://github.com/AIVIETNAM-AIO-NGUYENTHAINGOC/aws-e2e-mlops-pipeline#clean-up-delete-everything) trong README của họ, rồi mở trang Billing hôm sau để chắc là không còn gì chạy.

Lúc kiểm tra ngày 30/12/2026, repo đó không có file giấy phép. Đọc để học thì được, đừng chép code của họ vào repo của bạn.

## Tự kiểm tra

1. Vì sao ứng dụng phải báo lại lượt mua, trong khi API đã trả gợi ý thành công?
2. Gate đã tự động rồi, vì sao họ vẫn để người duyệt?
3. Hệ thống này thiếu gì nếu phải phục vụ một triệu người?

<details>
<summary>Đáp án</summary>

1. API chỉ biết nó đã trả lời. Trúng hay trượt thì phải có hành động thật của người dùng mới biết.
2. Gate chỉ kiểm tra những gì đã được viết thành số. Người duyệt xem những thứ còn lại, như thời điểm phát hành hoặc một nhóm người dùng bị thiệt.
3. Câu mở. Gợi ý: tự tăng số máy, cảnh báo độ trễ, chuyển traffic từng phần thay vì một lần.

</details>

---

[Roadmap](../ROADMAP.md) · [Ngày 7](../days/day-07/README.md) · [Project 1](../projects/01-ml-platform.md)
