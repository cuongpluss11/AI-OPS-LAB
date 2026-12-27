# Thực hành Ngày 2: Docker và CI

Phần 1: Nền tảng Ops · Đọc [lý thuyết](1-theory.md) trước · Cách làm việc với AI: xem [ROADMAP](../../ROADMAP.md#học-với-ai-mà-vẫn-hiểu-bản-chất)

| Bước | Việc | Phần | Thời gian ước lượng |
| --- | --- | --- | --- |
| [1](#bước-1-cài-docker-chạy-container-đầu-tiên) | Cài Docker, chạy container đầu tiên | Lõi | 30 phút |
| [2](#bước-2-đóng-gói-api) | Đóng gói API | Lõi | 60 phút |
| [3](#bước-3-chạy-cùng-prometheus-và-grafana) | Chạy cùng Prometheus và Grafana | Lõi | 45 phút |
| [4](#bước-4-ci-build-và-đẩy-image) | CI build và đẩy image | Lõi | 45 phút |
| [5](#bước-5-phá) | Phá | Lõi | 30 phút |
| [6](#bước-6-mở-rộng) | Quét lỗ hổng, pre-commit, branch protection | Mở rộng | 60 phút |

## Bước 1: Cài Docker, chạy container đầu tiên

Trên Windows, cài [Docker Desktop](https://docs.docker.com/desktop/setup/install/windows-install/) và bật tích hợp với Ubuntu trong phần WSL. Rồi thử:

```bash
docker run --rm python:3.12-slim python -c "print('xin chào')"
docker run -it --rm python:3.12-slim bash
```

Ở lệnh thứ hai, bạn đang đứng **trong** container. Chạy `ls /home` và `whoami`, tạo một file, thoát ra rồi chạy lại lệnh đó.

**Quan sát:** file vừa tạo đã mất, và bạn đang là `root`. Đó là hai điều mà bài lý thuyết nói tới.

## Bước 2: Đóng gói API

**Giao cho AI:**

> Viết `Dockerfile` và `.dockerignore` cho `labs/ml-platform`. Yêu cầu: nhiều tầng, base `python:3.12-slim`, cài bằng `uv sync --locked --no-dev`, cài thư viện trước rồi mới copy code để tận dụng cache. Có một tầng chạy `python -m demand.train` để tạo model, tầng cuối chỉ copy môi trường và model. Chạy bằng user thường, uvicorn nghe `0.0.0.0`, cổng lấy từ biến `PORT`, mặc định 8000. Healthcheck gọi `/health` bằng Python vì bản slim không có curl. Giải thích từng dòng.

**Kiểm tra:**

```bash
docker build -t demand labs/ml-platform
docker run -d --name demand -p 8000:8000 demand
docker ps                      # cột STATUS phải thành (healthy)
docker exec demand whoami      # không được là root
curl http://localhost:8000/health
docker images demand
docker rm -f demand
```

**Thử để hiểu cache:** sửa một chữ trong `api.py` rồi build lại, đọc dòng nào có chữ `CACHED`. Sau đó thêm một thư viện rồi build lại. Lần này những bước nào phải chạy lại, vì sao?

**Phải giải thích được:** từng dòng Dockerfile. Dòng nào bạn không biết bỏ đi thì hỏng gì, hãy bỏ thử.

## Bước 3: Chạy cùng Prometheus và Grafana

**Giao cho AI:**

> Viết `compose.yaml` ở thư mục gốc chạy ba service: `api` build từ `labs/ml-platform`, `prometheus`, `grafana`. Prometheus lấy số liệu của `api:8000/metrics` mỗi 5 giây. Ghim phiên bản image, không dùng `latest`. Grafana tự có sẵn datasource Prometheus. Dữ liệu Prometheus nằm trong volume.

**Kiểm tra:**

1. `docker compose up -d`, mở http://localhost:9090/targets. Target phải ở trạng thái **UP**.
2. Gửi vài request vào `/predict`, rồi chạy câu này trong Prometheus:

```text
sum by (status) (rate(http_requests_total{route="/predict"}[1m]))
histogram_quantile(0.95, sum by (le) (rate(http_request_duration_seconds_bucket{route="/predict"}[1m])))
```

3. Trong Grafana, vẽ hai câu đó thành hai biểu đồ. Datasource có địa chỉ `http://prometheus:9090`.

**Phải giải thích được:** vì sao địa chỉ là `prometheus:9090` mà không phải `localhost:9090`? Vì sao cần `rate()` mà không vẽ thẳng `http_requests_total`?

<details>
<summary>Đáp án câu rate()</summary>

Counter chỉ tăng, nên vẽ thẳng ra chỉ thấy một đường đi lên. Thứ ta muốn biết là *mỗi giây có bao nhiêu*, tức tốc độ tăng. `rate()` tính đúng thứ đó, và xử lý được cả lúc API khởi động lại làm counter về 0.

</details>

## Bước 4: CI build và đẩy image

**Giao cho AI:**

> Thêm job `image` vào `.github/workflows/ci.yml`, chỉ chạy khi job `check` xanh. Trên PR thì build thử, không đẩy. Trên `main` thì đẩy lên `ghcr.io/cuongpluss11/ai-ops-lab-demand` với tag là commit SHA. Dùng `GITHUB_TOKEN`, chỉ job này có quyền `packages: write`. Có cache layer. Ghim action bên thứ ba bằng commit SHA.

**Kiểm tra:** mở PR, job build xanh và chưa có image mới. Merge xong thì image xuất hiện trong mục Packages của tài khoản GitHub. Kéo về và chạy:

```bash
docker run --rm -p 8000:8000 ghcr.io/cuongpluss11/ai-ops-lab-demand:<SHA>
```

Package mới thường ở chế độ riêng tư. Để Ngày 3 deploy dễ, vào cài đặt của package chuyển sang **Public**. Hãy chắc chắn trong image không có secret trước khi làm việc này.

## Bước 5: Phá

**Phá cổng.** Đoán trước kết quả, rồi cho app nghe cổng 9000 nhưng vẫn chạy với `-p 8000:8000`. Chỉ dùng ba lệnh sau để tìm ra lỗi:

```bash
docker logs demand
docker inspect demand
docker ps
```

Manh mối: log nói app nghe cổng nào, `inspect` nói cổng nào được nối, và cột STATUS cho biết healthcheck ra sao.

**Phá test.** Sửa cho một test sai rồi mở PR. Job `image` phải không chạy. Xem xong thì đóng PR.

## Bước 6: Mở rộng

- **Trivy:** thêm bước quét image vào CI, ghim bằng commit SHA của một bản sau sự cố tháng 3/2026. Đọc báo cáo và tự hỏi: lỗ hổng này nằm trong gói nào, có bản vá chưa, app có dùng tới nó không?
- **pre-commit:** chạy ruff trước mỗi commit. Nó giúp nhanh hơn, nhưng không thay được CI, vì ai cũng bỏ qua được bằng `--no-verify`.
- **Branch protection:** bắt buộc qua PR và CI xanh. Thử đẩy thẳng vào `main` để thấy bị chặn.

## Ghi lại

Trong `docs/metrics.md`: kích thước image trước và sau khi tối ưu, thời gian CI khi không có và khi có cache. Trong `notes/day-02.md`, trả lời bằng lời của bạn: secret lọt vào một layer rồi bị xóa ở layer sau thì còn lộ không?

## Lỗi hay gặp

| Thấy | Nguyên nhân thường gặp |
| --- | --- |
| `Cannot connect to the Docker daemon` | Docker Desktop chưa chạy, hoặc chưa bật tích hợp WSL |
| Container thoát ngay | Xem `docker logs`. Thường là thiếu file model |
| `Permission denied` khi ghi file | User thường không có quyền với thư mục đó. Đừng sửa bằng cách quay lại root |
| Prometheus báo target DOWN | Dùng `localhost` thay cho tên service |
| CI báo `denied` khi đẩy image | Job thiếu `packages: write`, hoặc tên image có chữ hoa |

---

[← Lý thuyết](1-theory.md) · [Ngày 2](README.md) · [Ngày 3 →](../day-03/README.md)
