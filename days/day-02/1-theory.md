# Lý thuyết Ngày 2: Docker và CI

Phần 1: Nền tảng Ops · Đọc xong thì làm [trắc nghiệm trên web](README.md#trắc-nghiệm-và-thực-hành-trên-web) · Khoảng 1 giờ, theo ước lượng

Hôm nay xoay quanh một câu hỏi: **làm sao để thứ chạy được trên máy bạn cũng chạy y hệt trên máy khác, và làm sao chặn code hỏng trước khi nó tới đó?** Docker trả lời vế đầu, CI trả lời vế sau.

## 1. Vấn đề Docker giải quyết

API của bạn cần nhiều thứ hơn là code: đúng bản Python, đúng thư viện, file model, biến môi trường. Thiếu một thứ là hỏng. Câu "máy tôi chạy được mà" thật ra nghĩa là máy bạn có sẵn thứ mà máy kia không có.

Docker gói tất cả vào **một khối duy nhất**, rồi mang cả khối đó đi. Giống container ở cảng: cần cẩu không cần biết bên trong có gì, chỉ cần vỏ đúng chuẩn.

| Từ | Nghĩa | Ví như |
| --- | --- | --- |
| **Dockerfile** | Công thức để đóng gói | Công thức nấu ăn |
| **Image** | Gói đã đóng, chỉ đọc, không đổi nữa | Suất đồ ăn đông lạnh |
| **Container** | Một image đang chạy | Suất ăn đã hâm nóng |
| **Registry** | Kho chứa image, ở đây là GHCR của GitHub | Kho lạnh |

Từ một image chạy ra được nhiều container. Container chết thì dữ liệu ghi bên trong mất theo, nên dữ liệu cần giữ phải để ở ngoài (volume, database).

**Container không phải máy ảo.** Máy ảo mang theo cả một hệ điều hành. Container chỉ là một tiến trình bình thường, được nhân Linux cho nhìn thấy file, mạng và tiến trình của riêng nó. Vì vậy nó khởi động nhanh và nhẹ hơn.

## 2. Layer và cache: vì sao thứ tự dòng lại quan trọng

Mỗi lệnh sửa file trong Dockerfile tạo ra một **layer**, tức một lớp thay đổi chồng lên lớp trước. Docker giữ lại các lớp cũ để lần sau dùng lại. Quy tắc: **một lớp thay đổi thì mọi lớp sau nó phải làm lại.**

| Cách viết | Khi bạn sửa một dòng code |
| --- | --- |
| Copy toàn bộ code, rồi cài thư viện | Cài lại hết thư viện |
| Copy `pyproject.toml` và `uv.lock`, cài thư viện, rồi mới copy code | Chỉ làm lại bước copy code |

Nguyên tắc chung: thứ ít đổi đặt trước, thứ hay đổi đặt sau.

### Xóa ở lớp sau không xóa được lớp trước

Giả sử lớp 2 ghi một mật khẩu, lớp 3 xóa file đó. Nhìn vào container thì file đã biến mất. Nhưng lớp 2 vẫn nằm trong image, và ai tải image về cũng mở ra đọc được. Mình đã thử với một key giả: `ls` báo không có file, nhưng xuất image ra bằng `docker save` thì vẫn đọc được nguyên key.

Kết luận: **đừng bao giờ đưa secret vào lúc build.** Truyền nó vào lúc chạy, bằng biến môi trường hoặc secret manager. Đã lỡ lộ thì phải đổi key, vì xóa image không thu lại được bản người khác đã tải.

## 3. Một Dockerfile tốt cần gì

| Kỹ thuật | Ngăn chuyện gì |
| --- | --- |
| **Nhiều tầng (multi-stage):** tầng đầu cài đặt, tầng cuối chỉ copy kết quả | Mang theo công cụ build không cần lúc chạy |
| **Base image nhỏ:** `python:3.12-slim` | Tải chậm, nhiều gói thừa có lỗ hổng. Đo thử: bản slim 180 MB, bản đầy đủ 1,62 GB |
| **Chạy bằng user thường** | Kẻ tấn công lọt vào thì có luôn quyền root trong container |
| **Khóa phiên bản** (`uv.lock`) | Build hôm nay khác build tháng sau |
| **`.dockerignore`** | Copy nhầm `.env`, `.venv`, dữ liệu thô vào image |
| **Healthcheck** | Tiến trình còn sống nhưng không trả lời được mà không ai biết |

### Model nằm ở đâu?

File `model.joblib` không nằm trong git, nên image build trên CI sẽ thiếu nó. Có hai cách:

- **Đóng model vào image.** Một image là đủ để chạy, rollback image là rollback luôn model. Đổi model thì phải build lại.
- **Nạp model từ kho lúc khởi động.** Đổi model không cần build lại, nhưng kho sập thì API không khởi động được.

Hôm nay dùng cách một: một tầng build chạy `demand.train` để tạo model. Ngày 4 bạn làm cách hai và so sánh.

## 4. Mạng trong Docker: chỗ hay kẹt nhất

Mỗi container có `localhost` của riêng nó. Từ đó sinh ra ba lỗi kinh điển:

1. **API chỉ nghe ở `127.0.0.1`.** Bên trong container gọi được, bên ngoài thì không. Phải cho uvicorn nghe ở `0.0.0.0`.
2. **Sai cổng.** `-p 8000:9000` nghĩa là cổng 8000 của máy bạn nối vào cổng 9000 của container. App phải thật sự nghe cổng 9000. Dòng `EXPOSE` chỉ là ghi chú, không mở cổng nào cả.
3. **Container này gọi container kia bằng `localhost`.** Trong Compose, phải gọi bằng tên service, ví dụ `http://api:8000`.

**Compose** là một file mô tả nhiều container chạy cùng nhau. Hôm nay có ba: API, Prometheus và Grafana.

Prometheus **tự đi lấy** số liệu: cứ vài giây nó gọi `/metrics` của API rồi lưu lại. API không cần biết Prometheus tồn tại. Grafana thì không lưu số, nó chỉ hỏi Prometheus rồi vẽ.

## 5. CI: người gác cổng

CI chạy lại toàn bộ kiểm tra trên một máy **sạch** mỗi lần bạn đẩy code. "Sạch" là điểm quan trọng: quên commit một file thì máy bạn vẫn chạy, còn CI thì đỏ.

Chuỗi hôm nay:

```text
đẩy code → lint → test → build image → đẩy image lên GHCR
              đỏ ở đâu thì dừng ở đó
```

- Trên PR: kiểm tra và build thử, **không** đẩy image.
- Trên `main`: đẩy image.

### Vì sao tag bằng commit SHA

Tag chỉ là cái nhãn, dán lại lên image khác được. Nếu production chạy `latest` thì bạn không biết nó là bản nào, và không có gì để quay về. Tag bằng SHA thì nhìn image là biết đúng dòng code nào, và rollback chỉ là chạy lại SHA cũ.

### CI cũng là mục tiêu tấn công

CI giữ quyền đẩy image và deploy. Mỗi action bạn dùng là code của người khác chạy với quyền đó. Tháng 3/2026, kẻ tấn công chiếm được `trivy-action`, một công cụ quét bảo mật, rồi trỏ hàng chục tag cũ sang mã độc để lấy cắp secret trong CI ([Aqua Security](https://www.aquasec.com/blog/trivy-supply-chain-attack-what-you-need-to-know/)). Ai ghim theo tag thì dính, vì tag bị đổi được. Vì vậy:

- Ghim action của bên thứ ba bằng **commit SHA đầy đủ**.
- Mỗi job chỉ được cấp quyền tối thiểu.

## 6. Công nghệ trong bài

### Compose: chạy cả nhóm container bằng một file

**Chữa nỗi đau:** phải nhớ và gõ ba lệnh `docker run` dài, đúng thứ tự.

`compose.yaml` mô tả các **service**, và Compose tự tạo một mạng chung để chúng gọi nhau bằng tên. Dữ liệu cần giữ thì đặt vào **volume**, nếu không, xóa container là mất. Compose hợp với một máy. Nhiều máy, tự thay máy hỏng thì là việc của Kubernetes.

### Prometheus và PromQL: hỏi số liệu theo thời gian

Prometheus lưu số liệu theo thời gian, PromQL là ngôn ngữ để hỏi. Hai câu dùng gần như mọi ngày:

```text
sum by (status) (rate(http_requests_total[1m]))
histogram_quantile(0.95, sum by (le) (rate(http_request_duration_seconds_bucket[1m])))
```

- **`rate()`** đổi "tổng từ trước tới nay" thành "mỗi giây bao nhiêu". Vẽ thẳng một counter chỉ thấy đường đi lên. `rate()` cũng tự xử lý lúc API khởi động lại và counter về 0.
- **`histogram_quantile`** ước lượng p95 từ các khoảng. Khoảng chia thưa thì ước lượng lệch.

### Grafana: vẽ, không lưu

Grafana hỏi Prometheus rồi vẽ biểu đồ. Vẽ bằng tay thì xóa container là mất dashboard, nên hãy xuất ra JSON và để trong repo. Cách đó gọi là **provisioning**.

### GitHub Actions và GHCR

| Từ | Nghĩa |
| --- | --- |
| **Workflow** | Một file YAML, chạy khi có sự kiện như push hay PR |
| **Job** | Một nhóm bước chạy trên một máy sạch. Các job chạy song song, trừ khi khai báo `needs` |
| **Action** | Bước làm sẵn của người khác. Là code lạ, nên ghim bằng SHA |
| **`GITHUB_TOKEN`** | Chìa khóa tạm GitHub cấp cho mỗi job. Chỉ xin đúng quyền cần |
| **GHCR** | Kho image của GitHub, đẩy lên bằng quyền `packages: write` |

### Trivy, pre-commit, branch protection: ba lớp chặn

- **Trivy** quét image để tìm gói có lỗ hổng đã biết. Báo cáo thường dài. Hãy hỏi ba câu: đã có bản vá chưa, nằm trong gói nào, app có dùng tới không?
- **pre-commit** chạy lint trước mỗi commit trên máy bạn. Nhanh, nhưng ai cũng bỏ qua được bằng `--no-verify`.
- **Branch protection** bắt mọi thay đổi vào `main` phải qua PR và CI xanh. Đây mới là lớp không bỏ qua được theo thói quen.

## Tự kiểm tra

1. Image và container khác nhau ở đâu?
2. Sửa một dòng code mà Docker cài lại toàn bộ thư viện. Dockerfile sai ở đâu?
3. Container báo đang chạy nhưng trình duyệt không vào được. Kể hai nguyên nhân.
4. Vì sao không deploy bằng tag `latest`?
5. Test xanh trên máy bạn nhưng đỏ trên CI. Kể hai khả năng.

<details>
<summary>Đáp án</summary>

1. Image là gói đã đóng, chỉ đọc. Container là một lần chạy của gói đó.
2. Copy code trước bước cài thư viện, nên code đổi là lớp cài thư viện mất cache.
3. App nghe ở `127.0.0.1` thay vì `0.0.0.0`, hoặc cổng nối vào khác cổng app đang nghe.
4. Không biết nó là bản code nào, và nó đổi theo thời gian nên không có mốc để quay về.
5. Quên commit một file, thư viện cài tay mà không có trong `uv.lock`, hoặc test phụ thuộc dữ liệu chỉ có trên máy bạn.

</details>

---

[Ngày 2](README.md) · [Tiếp: trắc nghiệm trên web →](README.md#trắc-nghiệm-và-thực-hành-trên-web)
