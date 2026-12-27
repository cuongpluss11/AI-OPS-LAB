# Thực hành Ngày 3: Deploy, rollback, Terraform

Phần 1: Nền tảng Ops · Đọc [lý thuyết](1-theory.md) trước · Cách làm việc với AI: xem [ROADMAP](../../ROADMAP.md#học-với-ai-mà-vẫn-hiểu-bản-chất)

Bài này dùng Cloud Run. **Bước 1 có thể phát sinh chi phí**, nên đặt cảnh báo ngân sách trước và làm Bước 6 khi học xong. Mình chưa chạy thử phần cloud, vì cần tài khoản của bạn. Lệnh lấy theo tài liệu của Google.

| Bước | Việc | Phần | Thời gian ước lượng |
| --- | --- | --- | --- |
| [1](#bước-1-deploy-tay-lần-đầu) | Chuẩn bị tài khoản, deploy tay lần đầu | Lõi | 60 phút |
| [2](#bước-2-smoke-test) | Smoke test | Lõi | 20 phút |
| [3](#bước-3-tự-deploy-khi-merge) | Tự deploy khi merge | Lõi | 75 phút |
| [4](#bước-4-rollback-và-runbook) | Rollback và runbook | Lõi | 30 phút |
| [5](#bước-5-phá) | Phá và viết postmortem | Lõi | 40 phút |
| [6](#bước-6-mở-rộng) | Terraform, chi phí, ADR | Mở rộng | 90 phút |

## Bước 1: Deploy tay lần đầu

Làm tay một lần để biết máy sẽ làm thay bạn việc gì.

1. Tạo project trên Google Cloud, đặt [budget alert](https://docs.cloud.google.com/billing/docs/how-to/budgets). Cảnh báo chỉ gửi email, không tự tắt dịch vụ. Muốn chặn cứng thì đọc thêm về [ngân sách có trần chi](https://docs.cloud.google.com/billing/docs/how-to/budgets-spend-caps).
2. Cài [gcloud CLI](https://docs.cloud.google.com/sdk/docs/install), chạy `gcloud auth login` và `gcloud config set project <id>`.
3. Deploy image của Ngày 2:

```bash
gcloud services enable run.googleapis.com
gcloud run deploy demand \
  --image ghcr.io/cuongpluss11/ai-ops-lab-demand:<SHA> \
  --region asia-southeast1 --allow-unauthenticated --max-instances 2
```

Cloud Run kéo thẳng được image **công khai** trên `ghcr.io` ([tài liệu](https://docs.cloud.google.com/run/docs/deploying)). Image riêng tư thì phải đi qua Artifact Registry.

**Kiểm tra:** mở URL được in ra, thêm `/docs` vào cuối.

**Quan sát:** để yên 20 phút rồi gọi lại, đo bằng `curl -w '%{time_total}\n' -o /dev/null -s <URL>/health`. So lần đầu với lần thứ hai. Đó là cold start.

**Phải giải thích được:** vì sao có `--max-instances 2`? Nếu bỏ đi mà có người bắn một triệu request thì sao?

## Bước 2: Smoke test

**Giao cho AI:**

> Viết `scripts/smoke.sh` nhận một URL. Kiểm tra `/health` trả 200, và `/predict` với một request mẫu trả số trong khoảng 20 đến 150. Thử lại tối đa 5 lần vì có cold start. Sai thì in lý do và thoát mã khác 0. Thêm lệnh `make smoke URL=...`.

**Kiểm tra cả hai chiều:** chạy với URL đúng thì đạt, chạy với URL sai thì `echo $?` khác 0. Một bài kiểm tra chưa bao giờ đỏ thì chưa đáng tin.

## Bước 3: Tự deploy khi merge

**Giao cho AI:**

> Thêm job `deploy` sau job `image`, chỉ chạy trên `main`. Đăng nhập Google Cloud bằng Workload Identity Federation, không dùng key JSON. Deploy đúng image SHA vừa build với `--no-traffic --tag candidate`, chạy `scripts/smoke.sh` vào URL của candidate, đạt thì mới chuyển 100% traffic. Không cho hai lần deploy chạy cùng lúc. Kèm các lệnh `gcloud` để tôi tự tạo pool, provider và service account. Provider chỉ chấp nhận repo `cuongpluss11/AI-OPS-LAB`, service account chỉ có quyền cần thiết.

Đọc kỹ các lệnh `gcloud` trước khi chạy. Tìm dòng giới hạn tên repo. Thiếu nó thì repo của người khác có thể đăng nhập được.

**Kiểm tra:** đổi một chữ trong `title` của API rồi merge. Tính giờ từ lúc bấm merge tới lúc `/docs` hiện chữ mới.

## Bước 4: Rollback và runbook

```bash
gcloud run revisions list --service demand --region asia-southeast1
gcloud run services update-traffic demand --region asia-southeast1 --to-revisions <revision>=100
```

**Giao cho AI:** viết `make rollback TAG=<SHA>` tìm revision chạy đúng image đó rồi chuyển traffic, xong thì chạy smoke test.

Sau đó copy `docs/templates/runbook.md` thành `docs/runbooks/demand.md`. Chỉ điền phần rollback, chỗ xem log và chỗ xem metric. Bấm giờ một lần rollback theo đúng runbook. **Đạt khi dưới 5 phút.**

**Cẩn thận:** sau khi rollback, traffic bị ghim vào revision cũ. Theo [tài liệu](https://docs.cloud.google.com/run/docs/rollouts-rollbacks-traffic-migration), các lần deploy sau vẫn giữ cách chia đó, nên bản mới chạy mà không ai dùng. Sửa xong thì chạy lại `update-traffic` với `--to-latest`.

## Bước 5: Phá

1. Đặt `MODEL_PATH` trỏ vào file không tồn tại rồi deploy với `--no-traffic`.
2. Đoán trước: revision có lên được không, người dùng có bị ảnh hưởng không?
3. Lần hai, phá theo cách khó hơn: để API khởi động được nhưng `/predict` trả lỗi. Bước nào bắt được?
4. Viết postmortem 10 dòng theo `docs/templates/postmortem.md`: chuyện gì xảy ra, phát hiện lúc nào, sửa lúc nào, vì sao hệ thống để lọt, sẽ thay đổi gì.

## Bước 6: Mở rộng

- **Terraform:** mô tả service trong `infra/`. Vì service đã có sẵn, cần `import` nó hoặc xóa đi tạo lại. Chạy `plan`, đọc từng dòng, rồi mới `apply`. Sửa tay `max-instances` trên web, chạy `plan` lại để thấy drift. Cuối cùng `destroy`.
- **Chi phí:** dùng [trang giá](https://cloud.google.com/run/pricing) để tính cho 10.000 request mỗi ngày, rồi tính lại khi luôn giữ một instance chạy. Con số nào lớn hơn, vì sao?
- **ADR:** ghi vì sao chọn nền tảng này, đã bỏ những lựa chọn nào, và khi nào nên xem lại.
- **Dọn dẹp:** `gcloud run services delete demand --region asia-southeast1` khi không dùng nữa.

## Ghi lại

Trong `docs/metrics.md`: thời gian từ merge tới chạy thật, thời gian rollback, cold start. Trong `notes/day-03.md`: container chết lúc 2 giờ sáng, 5 phút đầu bạn xem gì?

## Lỗi hay gặp

| Thấy | Nguyên nhân thường gặp |
| --- | --- |
| `failed to start and listen on the port` | Không đọc biến `PORT`, chỉ nghe `127.0.0.1`, hoặc app chết lúc khởi động. Xem log của revision |
| Không kéo được image | Package trên GHCR còn riêng tư, hoặc sai SHA |
| `Permission denied` trong CI | Thiếu quyền deploy, hoặc thiếu quyền dùng service account của service |
| Deploy xong vẫn thấy bản cũ | Traffic đang bị ghim vào revision cũ |
| Bị tắt vì hết bộ nhớ | Pandas và scikit-learn nặng. Tăng `--memory` |

---

[← Lý thuyết](1-theory.md) · [Ngày 3](README.md) · [Ngày 4 →](../day-04/README.md)
