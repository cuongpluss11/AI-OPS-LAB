# Lý thuyết Ngày 3: Deploy, rollback, Terraform

Phần 1: Nền tảng Ops · Đọc xong thì làm [trắc nghiệm trên web](README.md#trắc-nghiệm-và-thực-hành-trên-web) · Khoảng 1 giờ, theo ước lượng

Hôm nay xoay quanh một câu hỏi: **khi bản mới hỏng, mất bao lâu để người dùng lại bình thường?** Không ai tránh được mọi lỗi. Người làm Ops giỏi là người làm cho lỗi ngắn và rẻ.

## 1. Deploy thật ra là gì

Deploy gồm bốn việc: đưa image tới máy, đưa cấu hình vào, khởi động, rồi chuyển traffic sang. Hỏng ở việc nào thì dấu hiệu khác nhau ở việc đó.

| Kiểu chạy | Bạn lo | Nhà cung cấp lo |
| --- | --- | --- |
| Máy chủ ảo (EC2) | Hệ điều hành, cập nhật, Docker, khởi động lại, HTTPS | Phần cứng |
| Container có quản lý (Cloud Run) | Image, cấu hình | Máy, mở rộng, HTTPS |
| Kubernetes | Rất nhiều thứ, đổi lại rất linh hoạt | Tùy bản |

Bài này dùng **Cloud Run** vì bạn chỉ cần đưa image, và nó giữ sẵn các bản cũ để quay lại. Dùng EC2 cũng được, nguyên lý không đổi, chỉ là nhiều việc tay hơn.

### Ba điều Cloud Run đòi hỏi

1. **Nghe đúng cổng trong biến `PORT`.** Vì vậy Ngày 2 cổng được đọc từ biến môi trường.
2. **Không giữ trạng thái.** Container có thể bị tắt hoặc nhân bản bất cứ lúc nào, file ghi bên trong sẽ mất. Service như vậy gọi là **stateless**.
3. **Chịu được khởi động nguội (cold start).** Không có request thì nó tắt hết để khỏi tốn tiền. Request đầu tiên sau đó phải chờ khởi động và nạp model.

## 2. Revision: chìa khóa của rollback

Mỗi lần deploy, Cloud Run tạo một **revision**: bản chụp gồm image và cấu hình, không sửa được nữa. Traffic là một thứ tách riêng, trỏ vào revision nào cũng được.

```text
revision 1 (image A) ← 100% traffic
revision 2 (image B) ← 0%      deploy xong, chưa release
```

Nhờ tách như vậy, rollback chỉ là **đổi hướng traffic**, không phải build lại. Vì thế nó nhanh.

### Rollback không cứu được mọi thứ

- **Dữ liệu.** Bản mới đã đổi cấu trúc database thì code cũ có thể không đọc được nữa. Cách an toàn là *thêm trước, xóa sau*: thêm cột mới, chạy ổn rồi lần sau mới xóa cột cũ.
- **Việc đã làm.** Email đã gửi, tiền đã trừ thì không quay lại được.
- **Secret đã đổi.** Bản cũ có thể trỏ vào key không còn dùng được.

## 3. Đường đi của một lần deploy an toàn

```text
merge → build image theo SHA → deploy, 0% traffic → smoke test → chuyển traffic
                                                       │ hỏng
                                                       └→ dừng, bản cũ vẫn phục vụ
```

**Smoke test** là vài kiểm tra nhanh trên bản *đã deploy*: `/health` trả 200, một request `/predict` mẫu ra con số hợp lý. Tên gọi từ việc cắm điện xem có bốc khói không. Nó bắt được thứ unit test không thấy: thiếu biến môi trường, sai cổng, thiếu quyền.

`/health` thôi chưa đủ. API có thể báo khỏe mà mọi dự đoán đều lỗi, nên phải thử cả một request thật.

## 4. GitHub đăng nhập cloud bằng cách nào

Cách cũ là tạo một key rồi dán vào GitHub Secrets. Key đó sống mãi, lộ là mất.

Cách nên dùng là **Workload Identity Federation**. Mỗi lần chạy, GitHub cấp một tấm vé ngắn hạn ghi rõ "đây là repo X, nhánh Y". Cloud kiểm tra vé rồi cho quyền trong thời gian ngắn. Không có key nào để lộ. Hai chi tiết phải nhớ: chỉ chấp nhận **đúng repo của bạn**, và chỉ cho quyền deploy đúng service đó (**least privilege**).

Thêm hai luật cho job deploy: chỉ chạy **sau khi CI đạt**, và chỉ chạy khi phần code liên quan thay đổi. Sửa một dòng README thì không có lý do gì để train lại hay deploy lại.

## 5. Terraform: hạ tầng là file

Bấm chuột trên trang cloud thì tháng sau không ai nhớ đã bấm gì. Terraform cho bạn viết **trạng thái mong muốn**, rồi nó tự tính cần làm gì để tới đó.

| Lệnh | Việc |
| --- | --- |
| `plan` | So file với thực tế, in ra sẽ thêm, sửa, xóa gì. Chưa làm gì cả |
| `apply` | Làm đúng như plan |
| `destroy` | Xóa hết những gì nó quản lý |

- **State** là file ghi những gì Terraform đang quản lý. Nó có thể chứa secret, nên không commit. `.gitignore` của repo đã chặn sẵn.
- **Drift hạ tầng** là khi ai đó sửa tay trên web nên thực tế lệch với file. `plan` sẽ lộ ra. Đừng nhầm với drift dữ liệu ở Ngày 7.
- **Một thứ chỉ nên có một chủ.** Nếu CI đổi image mà Terraform cũng quản lý image, lần `apply` sau sẽ kéo image về bản cũ. Cần bảo Terraform bỏ qua trường đó (`ignore_changes`).

Khi đọc plan, tìm chữ `destroy` và `replace` trước tiên. Đó là chỗ mất dữ liệu.

## 6. Năm phút đầu của sự cố

Việc đầu tiên là **giảm thiệt hại**, chưa phải tìm nguyên nhân gốc.

1. Người dùng có bị ảnh hưởng không, bao nhiêu? Xem tỷ lệ lỗi và độ trễ.
2. Có gì vừa thay đổi? Deploy, cấu hình, secret.
3. Vừa deploy xong thì **rollback trước, điều tra sau**.
4. Không có deploy nào thì xem log của lần khởi động gần nhất: thiếu bộ nhớ, thiếu cấu hình, hay dịch vụ khác sập.
5. Ghi lại mốc giờ ngay, sau này viết postmortem cần tới.

**Runbook** là các bước này viết sẵn thành lệnh copy được. Lúc 2 giờ sáng, không ai nên phải nghĩ.

## 7. Công nghệ trong bài

### Reverse proxy và Caddy: người đứng ở cửa

**Chữa nỗi đau:** đổi container là người dùng bị ngắt, vì họ nối thẳng vào container đó.

Reverse proxy đứng trước ứng dụng, nhận mọi request rồi chuyển vào trong. Người dùng chỉ biết proxy, nên bạn đổi thứ phía sau mà họ không hay. **Caddy** là một proxy cấu hình ngắn, có sẵn HTTPS tự động. Nginx và Traefik làm cùng vai trò.

```text
người dùng → Caddy → bản cũ (đang nhận traffic)
                  ⇢ bản mới (đang được smoke test)
```

Bài thực hành dùng Caddy để tự dựng lại đúng thứ Cloud Run làm sẵn cho bạn.

### Cloud Run: ba cờ cần hiểu

| Cờ | Để làm gì |
| --- | --- |
| `--no-traffic --tag candidate` | Đưa bản mới lên một địa chỉ riêng để thử, người dùng chưa chạm vào |
| `--max-instances` | Trần số máy. Không có trần thì một đợt bắn phá biến thành hóa đơn |
| `--to-latest` | Trả traffic về chế độ tự theo bản mới nhất |

**Bẫy:** sau khi rollback, traffic bị ghim vào bản cũ. Các lần deploy sau [vẫn giữ cách chia đó](https://docs.cloud.google.com/run/docs/rollouts-rollbacks-traffic-migration), nên bản mới chạy mà không ai dùng.

### Ngân sách và cảnh báo

Budget alert chỉ **gửi tin**, không tự tắt dịch vụ. Vì vậy nó đi kèm hai thứ: trần số máy, và thói quen xóa tài nguyên khi học xong.

### Terraform: thêm hai lệnh hay gặp

- **`import`** đưa một tài nguyên đã tạo bằng tay vào quyền quản lý của Terraform. Thiếu bước này, Terraform sẽ cố tạo cái thứ hai.
- **`plan` chạy định kỳ** là cách rẻ nhất để phát hiện có người sửa tay.

### CloudFormation: Terraform của riêng AWS

Cùng ý tưởng: hạ tầng nằm trong một file, tạo hay xóa cả cụm bằng một lệnh. CloudFormation chỉ dành cho AWS và AWS giữ state hộ bạn. Terraform dùng được cho nhiều nhà cung cấp, đổi lại bạn phải tự giữ state. Gặp file `template.yaml` trong một repo AWS thì thường là nó.

### ADR: ghi lại vì sao

ADR là một trang ghi **một quyết định**: bối cảnh, các lựa chọn, chọn gì, và khi nào nên xem lại. Nó chữa câu hỏi sáu tháng sau: "Sao hồi đó lại chọn cái này?"

## Tự kiểm tra

1. Vì sao rollback bằng cách đổi traffic nhanh hơn build lại bản cũ?
2. `/health` trả 200 mà người dùng vẫn lỗi. Có thể vì sao?
3. Kể một trường hợp rollback code không cứu được.
4. Vì sao dùng vé ngắn hạn thay cho key?
5. `terraform plan` in `1 to destroy` trên database. Bạn làm gì?

<details>
<summary>Đáp án</summary>

1. Bản cũ vẫn còn nguyên dưới dạng revision, chỉ cần trỏ traffic lại.
2. `/health` chỉ nói tiến trình còn sống. Dự đoán có thể lỗi vì model sai, thiếu biến, hoặc dịch vụ phụ thuộc hỏng.
3. Bản mới đã xóa một cột trong database, hoặc đã gửi email sai.
4. Vé hết hạn rất nhanh và gắn với đúng repo. Key thì sống mãi, ai có cũng dùng được.
5. Dừng, không `apply`. Tìm xem dòng nào làm nó phải xóa, thường là đổi một thuộc tính không sửa tại chỗ được.

</details>

---

[Ngày 3](README.md) · [Tiếp: trắc nghiệm trên web →](README.md#trắc-nghiệm-và-thực-hành-trên-web)
