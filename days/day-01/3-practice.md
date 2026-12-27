# Thực hành Ngày 1: cách làm từng bước

Phần 1: Nền tảng Ops · Đọc [REST API](1-rest.md) và [lý thuyết](2-theory.md) trước

Làm xong, API dự báo taxi có `/metrics`, có log JSON, có số đo p50 và p95, và bạn có một PR đã merge.

Mỗi bước có lệnh, code đầy đủ, giải thích và cách kiểm tra. **Nên đọc phần "Cần làm", tự viết thử 15 phút, rồi mới xem code.** Gõ lại thay vì copy thì nhớ lâu hơn.

| Bước | Việc | Phần | Thời gian ước lượng |
|---|---|---|---|
| [1](#bước-1-cài-máy-và-chạy-repo) | Cài máy và chạy repo | Lõi | 45 phút |
| [2](#bước-2-đọc-code) | Đọc code | Lõi | 40 phút |
| [3](#bước-3-thêm-metric-và-log-json) | Thêm metric và log JSON | Lõi | 60 phút |
| [4](#bước-4-viết-test) | Viết test | Lõi | 15 phút |
| [5](#bước-5-đo-p50-và-p95) | Đo p50 và p95 | Lõi | 20 phút |
| [6](#bước-6-phá-xóa-model) | Phá: xóa model | Lõi | 15 phút |
| [7](#bước-7-cấu-hình-bằng-biến-môi-trường) | Cấu hình bằng biến môi trường | Mở rộng | 20 phút |
| [8](#bước-8-ghi-số-đo-và-ghi-chú) | Ghi số đo và ghi chú | Lõi | 20 phút |
| [9](#bước-9-mở-pr) | Mở PR | Lõi | 15 phút |
| [10](#bước-10-chuẩn-bị-cho-các-ngày-sau) | Chuẩn bị cho các ngày sau | Mở rộng | 45 phút |

## Bước 1: Cài máy và chạy repo

**Cần làm:** chạy được `make setup`, `make check`, `make train`, `make serve`.

### 1.1. Cài WSL2 (chỉ trên Windows)

Mở PowerShell bằng quyền admin, chạy lệnh này rồi khởi động lại máy ([hướng dẫn của Microsoft](https://learn.microsoft.com/en-us/windows/wsl/install)):

```powershell
wsl --install
```

Mở **Ubuntu** từ Start menu và đặt tên người dùng, mật khẩu khi được hỏi. Mọi lệnh từ đây chạy trong Ubuntu.

### 1.2. Cài công cụ

```bash
sudo apt update && sudo apt install -y git make curl gh
curl -LsSf https://astral.sh/uv/install.sh | sh
exec bash
```

| Công cụ | Để làm gì |
|---|---|
| `git`, `gh` | Quản lý code, đăng nhập GitHub và mở PR |
| `make` | Chạy các lệnh ngắn định nghĩa trong `Makefile` |
| `uv` | Cài Python và thư viện đúng phiên bản ghi trong `uv.lock` |

`exec bash` nạp lại terminal để nhận lệnh `uv`.

### 1.3. Đăng nhập và tải repo

```bash
gh auth login
git config --global user.name "cuongpluss11"
git config --global user.email "<email trên GitHub của bạn>"

cd ~
git clone https://github.com/cuongpluss11/AI-OPS-LAB.git
cd AI-OPS-LAB
git switch -c day-01
```

Để repo trong `~`, đừng để ở `/mnt/c`, vì đọc ghi file ở đó chậm hơn nhiều. `git switch -c day-01` tạo nhánh riêng, nên `main` luôn là bản chạy được.

### 1.4. Chạy

```bash
make setup
make check
make train
make serve
```

| Lệnh | Việc | Đạt khi |
|---|---|---|
| `make setup` | Cài thư viện cho hai lab | Không báo lỗi |
| `make check` | Lint, test và eval, giống CI | Có `9 passed`, `8 passed` và `Eval gate: ĐẠT` |
| `make train` | Tải khoảng 14 MB dữ liệu, train, lưu `artifacts/model.joblib` | `mae_model` khoảng 3,52 và `mae_baseline` khoảng 4,19 |
| `make serve` | Chạy API, tự nạp lại khi sửa code | Mở được http://localhost:8000/docs |

Trên trang `/docs`, mở `POST /predict`, bấm **Try it out** và gửi:

```json
{"zone_id": 74, "pickup_hour": "2020-02-28T18:00:00", "lag_24h": 60, "lag_168h": 55}
```

Kết quả là mã 200 và khoảng 62,5 chuyến.

## Bước 2: Đọc code

**Cần làm:** đọc `labs/ml-platform/src/demand` theo thứ tự `data.py`, `train.py`, `api.py`, rồi trả lời năm câu dưới đây.

Đường đi của dữ liệu:

1. `download_month` tải file của từng tháng.
2. `load_trips` đọc hai cột: giờ đón và khu vực.
3. `hourly_demand` đếm số chuyến theo khu vực và giờ, giờ không có chuyến ghi là 0.
4. `add_features` thêm giờ, thứ, `lag_24h` và `lag_168h`.
5. `split_by_time` tách 7 ngày cuối làm tập test.
6. `train` và `evaluate` train model rồi so với baseline.
7. `api.py` nạp file model và phục vụ dự đoán.

<details>
<summary>1. Vì sao split_by_time lấy 7 ngày cuối, không chia ngẫu nhiên?</summary>

Khi chạy thật, model chỉ biết quá khứ. Chia ngẫu nhiên thì nó được học những ngày nằm sau ngày bị hỏi, nên điểm đẹp giả tạo.

</details>

<details>
<summary>2. Vì sao feature gần nhất là lag_24h, không có lag_1h?</summary>

Bài toán là dự báo trước 24 giờ. Lúc dự báo, số chuyến của một giờ ngay trước giờ cần đoán chưa xảy ra.

</details>

<details>
<summary>3. Model phải thắng cái gì thì mới đáng dùng?</summary>

Baseline "giống giờ này tuần trước". Không thắng được thì dùng luôn baseline, vừa rẻ vừa dễ hiểu.

</details>

<details>
<summary>4. Model được nạp lúc nào?</summary>

Một lần lúc khởi động, trong hàm `lifespan`. Nạp trong `predict` thì request nào cũng phải đọc lại file.

</details>

<details>
<summary>5. Gửi lag_24h = -1 thì nhận mã nào, dòng nào chặn?</summary>

422. Dòng chặn là `lag_24h: float = Field(ge=0, ...)` trong class `PredictRequest`.

</details>

## Bước 3: Thêm metric và log JSON

**Cần làm:** mọi request được đếm, được đo độ trễ, và in ra một dòng JSON có `request_id`. Metric xem được ở `/metrics`.

### 3.1. Cài thư viện

```bash
cd ~/AI-OPS-LAB/labs/ml-platform
uv add prometheus-client
```

`uv add` sửa cả `pyproject.toml` và `uv.lock`. Hai file này phải được commit cùng nhau.

### 3.2. Tạo `src/demand/observability.py`

```python
"""Metric cho Prometheus và log JSON cho mọi request."""

import json
import logging
import sys
import time
import uuid
from datetime import UTC, datetime

from fastapi import FastAPI, Request, Response
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest

REQUESTS = Counter("http_requests_total", "Số request", ["method", "route", "status"])
LATENCY = Histogram(
    "http_request_duration_seconds",
    "Độ trễ (giây)",
    ["method", "route"],
    buckets=[0.005, 0.01, 0.025, 0.05, 0.06, 0.07, 0.08, 0.1, 0.15, 0.25, 0.5, 1, 2.5],
)

logger = logging.getLogger("demand")


class JsonFormatter(logging.Formatter):
    """Biến mỗi dòng log thành một object JSON."""

    def format(self, record: logging.LogRecord) -> str:
        entry = {
            "time": datetime.fromtimestamp(record.created, UTC).isoformat(),
            "level": record.levelname,
            "message": record.getMessage(),
            **getattr(record, "fields", {}),
        }
        if record.exc_info:
            entry["exception"] = self.formatException(record.exc_info)
        return json.dumps(entry, ensure_ascii=False)


def setup_logging() -> None:
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(JsonFormatter())
    logger.handlers = [handler]
    logger.setLevel(logging.INFO)
    logger.propagate = False


def setup_observability(app: FastAPI) -> None:
    setup_logging()

    @app.middleware("http")
    async def observe(request: Request, call_next):
        request_id = request.headers.get("X-Request-ID") or str(uuid.uuid4())
        status = 500
        error = None
        start = time.perf_counter()
        try:
            response = await call_next(request)
            status = response.status_code
            response.headers["X-Request-ID"] = request_id
            return response
        except Exception as exc:
            error = exc
            raise
        finally:
            duration = time.perf_counter() - start
            route = getattr(request.scope.get("route"), "path", "unmatched")
            REQUESTS.labels(request.method, route, str(status)).inc()
            LATENCY.labels(request.method, route).observe(duration)
            logger.log(
                logging.ERROR if status >= 500 else logging.INFO,
                "request",
                exc_info=error,
                extra={
                    "fields": {
                        "request_id": request_id,
                        "method": request.method,
                        "route": route,
                        "status": status,
                        "duration_ms": round(duration * 1000, 2),
                    }
                },
            )

    @app.get("/metrics")
    def metrics() -> Response:
        return Response(generate_latest(), headers={"Content-Type": CONTENT_TYPE_LATEST})
```

Giải thích từng phần:

- **`REQUESTS`** có ba label: method, route, status. Cả ba đều có ít giá trị nên số chuỗi không phình to.
- **`LATENCY`** đo bằng giây, là đơn vị Prometheus khuyên dùng. Bucket đặt dày quanh 50 đến 100 ms, vùng mà API này thường rơi vào, để p95 ước lượng sát hơn.
- **`JsonFormatter`** gom thông tin vào một `dict` rồi đổi thành JSON. Khi có lỗi thì thêm `exception`, nên cả traceback nằm gọn trong một dòng.
- **`request_id`** lấy từ header `X-Request-ID` nếu client gửi, không có thì tạo mới. Response trả lại đúng mã đó.
- **`status = 500` đặt sẵn từ đầu.** Nếu code bên trong ném lỗi thì dòng `status = response.status_code` không bao giờ chạy, và giá trị 500 được giữ lại.
- **`finally`** chạy cả khi thành công lẫn khi có lỗi, nên không request nào bị bỏ sót.
- **`raise`** ném lỗi đi tiếp. Middleware chỉ ghi nhận, không được giấu lỗi.
- **`request.scope.get("route")`** cho ra mẫu đường dẫn như `/predict`. URL lạ không khớp route nào thì gộp vào `unmatched`.
- **`time.perf_counter()`** dùng để đo khoảng thời gian. `time.time()` có thể nhảy khi đồng hồ hệ thống được chỉnh.

### 3.3. Gắn vào `src/demand/api.py`

Thêm một dòng import, ngay dưới dòng import `FEATURES`:

```python
from demand.data import FEATURES
from demand.observability import setup_observability
```

Gọi hàm ngay sau khi tạo `app`:

```python
app = FastAPI(title="Taxi demand", lifespan=lifespan)
setup_observability(app)
```

### 3.4. Tắt access log của uvicorn

Uvicorn tự in một dòng chữ thường cho mỗi request, lẫn vào log JSON. Trong `Makefile` ở thư mục gốc, sửa lệnh `serve`:

```makefile
	cd $(ML) && uv run uvicorn demand.api:app --reload --no-access-log
```

Dòng này phải bắt đầu bằng phím Tab, không phải dấu cách.

### 3.5. Kiểm tra

Chạy `make serve` từ thư mục gốc. Ở terminal thứ hai:

```bash
curl -i -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -H "X-Request-ID: test-123" \
  -d '{"zone_id": 74, "pickup_hour": "2020-02-28T18:00:00", "lag_24h": 60, "lag_168h": 55}'
curl http://localhost:8000/la-la
curl -s http://localhost:8000/metrics | grep '^http_requests_total'
```

Đạt khi response đầu tiên có header `x-request-id: test-123`, và lệnh cuối in ra:

```text
http_requests_total{method="POST",route="/predict",status="200"} 1.0
http_requests_total{method="GET",route="unmatched",status="404"} 1.0
```

Terminal chạy API in ra một dòng JSON cho mỗi request:

```json
{"time": "2026-12-27T04:52:16.615758+00:00", "level": "INFO", "message": "request", "request_id": "test-123", "method": "POST", "route": "/predict", "status": 200, "duration_ms": 27.46}
```

Giờ trong log là UTC, chậm hơn giờ Việt Nam 7 tiếng.

## Bước 4: Viết test

**Cần làm:** có test cho metric, `request_id` và trường hợp code bị lỗi, để lần sau sửa code không làm hỏng mà không biết.

Tạo `tests/test_observability.py`:

```python
import joblib
import pytest
from fastapi.testclient import TestClient

from demand.api import app

BODY = {"zone_id": 74, "pickup_hour": "2020-02-28T18:00:00", "lag_24h": 60, "lag_168h": 55}


class FakeModel:
    def predict(self, features):
        return [1.0]


@pytest.fixture
def client(tmp_path, monkeypatch):
    path = tmp_path / "model.joblib"
    joblib.dump(FakeModel(), path)
    monkeypatch.setenv("MODEL_PATH", str(path))
    with TestClient(app) as client:
        yield client


def test_metrics_count_requests_and_errors(client):
    client.post("/predict", json=BODY)
    client.post("/predict", json=BODY | {"lag_24h": -1})
    text = client.get("/metrics").text
    assert 'http_requests_total{method="POST",route="/predict",status="200"}' in text
    assert 'http_requests_total{method="POST",route="/predict",status="422"}' in text
    assert "http_request_duration_seconds_bucket" in text


def test_unknown_urls_do_not_create_new_labels(client):
    client.get("/la-la-123")
    assert "la-la-123" not in client.get("/metrics").text


def test_request_id_is_kept_or_created(client):
    sent = client.get("/health", headers={"X-Request-ID": "abc"})
    assert sent.headers["X-Request-ID"] == "abc"
    assert client.get("/health").headers["X-Request-ID"]


def test_crashes_are_counted_as_500(client):
    app.state.model = None  # gọi None.predict(...) sẽ ném lỗi
    crashing = TestClient(app, raise_server_exceptions=False)
    assert crashing.post("/predict", json=BODY).status_code == 500
    text = crashing.get("/metrics").text
    assert 'http_requests_total{method="POST",route="/predict",status="500"}' in text
```

- **`FakeModel`** thay cho model thật, nên test chạy nhanh và không cần train.
- **`client`** khởi động app với file model tạm. `with TestClient(app)` mới kích hoạt `lifespan`.
- **`test_crashes_are_counted_as_500`** cố tình làm hỏng model. Đây là test đáng giá nhất: nếu request bị lỗi mà không được đếm là 500, nó sẽ đỏ.

```bash
uv run pytest
```

Đạt khi có `13 passed`. Thử thêm: tạm đổi `status = 500` thành `status = 200` trong `observability.py`, chạy lại và xem test nào đỏ, rồi trả lại như cũ.

## Bước 5: Đo p50 và p95

**Cần làm:** gửi tải đều đặn trong 30 giây rồi đọc p50, p95 của `/predict`.

```bash
uv add --dev locust
```

Tạo `labs/ml-platform/locustfile.py`:

```python
from locust import HttpUser, constant_throughput, task


class PredictUser(HttpUser):
    wait_time = constant_throughput(5)  # mỗi người dùng gửi 5 request mỗi giây

    @task
    def predict(self):
        self.client.post(
            "/predict",
            json={
                "zone_id": 74,
                "pickup_hour": "2020-02-28T18:00:00",
                "lag_24h": 60,
                "lag_168h": 55,
            },
        )
```

Tắt `make serve` bằng Ctrl+C. Chạy API không có `--reload`, vì chế độ đó dành cho lúc viết code. Cả hai lệnh đều chạy trong `labs/ml-platform`.

Terminal 1:

```bash
uv run uvicorn demand.api:app --no-access-log
```

Terminal 2:

```bash
uv run locust --headless -u 10 -r 10 -t 30s --host http://localhost:8000
```

| Tham số | Nghĩa |
|---|---|
| `--headless` | Chạy trong terminal, không mở giao diện web |
| `-u 10` | 10 người dùng giả lập |
| `-r 10` | Thêm 10 người dùng mỗi giây cho tới khi đủ |
| `-t 30s` | Chạy 30 giây |

Tổng tải khoảng 50 request mỗi giây. Đọc bảng `Response time percentiles` ở cuối, cột `50%` là p50 và `95%` là p95. Trên một máy cloud nhỏ, kết quả là p50 60 ms, p95 64 ms, không có request lỗi. Máy bạn sẽ ra số khác.

So với histogram của chính API:

```bash
curl -s http://localhost:8000/metrics | grep 'duration_seconds_bucket.*predict'
```

Lấy tổng số request (dòng `le="+Inf"`) nhân 0,95. Bucket đầu tiên có số lớn hơn hoặc bằng kết quả đó là nơi chứa p95. Ở lần chạy trên, tổng là 1.501, nhân 0,95 được 1.426, rơi vào bucket 0,06 đến 0,07 giây, khớp với 64 ms của Locust.

**Muốn thử thêm:** tăng `-u` lên 20, 40, 80 và ghi lại p95. Điểm p95 bắt đầu tăng vọt là giới hạn của một tiến trình API trên máy bạn.

## Bước 6: Phá: xóa model

**Cần làm:** đoán trước chuyện gì sẽ xảy ra, rồi chạy API khi thiếu file model.

```bash
mv artifacts/model.joblib /tmp/
uv run uvicorn demand.api:app
echo $?
mv /tmp/model.joblib artifacts/
```

Đạt khi API dừng ngay, in `FileNotFoundError` kèm tên file, và `echo $?` in ra số khác 0 (ở lần chạy thử là 3).

Đừng dùng `make serve` cho bài này. `--reload` giữ tiến trình cha sống để chờ bạn sửa code, nên trông như service chưa dừng.

<details>
<summary>Vì sao dừng ngay lúc khởi động tốt hơn là chạy rồi trả lỗi 500?</summary>

- Công cụ deploy thấy mã thoát khác 0, không chuyển traffic sang bản mới, và bản cũ vẫn phục vụ.
- Nếu service vẫn chạy, `/health` vẫn trả `ok` nên không ai biết, trong khi mọi dự đoán đều lỗi.
- Lỗi lúc khởi động nói rõ thiếu file nào. Lỗi 500 thì phải lục log mới ra.

</details>

## Bước 7: Cấu hình bằng biến môi trường

**Cần làm:** thay `os.environ.get(...)` bằng một class cấu hình có kiểu dữ liệu rõ ràng.

Cùng một code chạy ở máy bạn, trong Docker và trên cloud, chỉ khác cấu hình. Để cấu hình ngoài code thì không phải sửa code cho từng nơi, và không lỡ commit key.

```bash
uv add pydantic-settings
```

Tạo `src/demand/settings.py`:

```python
"""Cấu hình đọc từ biến môi trường hoặc file .env."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    model_path: str = "artifacts/model.joblib"
```

Trong `api.py`, xóa `import os`, thêm import, rồi sửa dòng nạp model:

```python
from demand.observability import setup_observability
from demand.settings import Settings
```

```python
app.state.model = joblib.load(Settings().model_path)
```

Tạo `labs/ml-platform/.env.example`:

```text
MODEL_PATH=artifacts/model.joblib
```

- `MODEL_PATH` tự khớp với `model_path`, không phân biệt hoa thường.
- Thứ tự ưu tiên: biến môi trường, rồi file `.env`, rồi giá trị mặc định.
- `.env.example` được commit để người khác biết cần những biến nào. `.env` chứa giá trị thật và đã nằm trong `.gitignore`.
- `Settings()` được tạo trong `lifespan`, không phải ở đầu file, để test đổi được `MODEL_PATH` trước khi app khởi động.

Kiểm tra:

```bash
uv run pytest
MODEL_PATH=artifacts/khong-co.joblib uv run uvicorn demand.api:app
```

Đạt khi test vẫn `13 passed`, và lệnh thứ hai dừng với lỗi có tên `artifacts/khong-co.joblib`.

## Bước 8: Ghi số đo và ghi chú

### 8.1. Số đo

Mở `docs/metrics.md`. Điền giá trị và mã commit cho hai dòng MAE, lấy từ `artifacts/metrics.json`. Hai dòng của BM25 lấy từ kết quả `make eval`. Thêm hai dòng độ trễ:

```markdown
| 1 | p50 của `/predict` | ... ms | ... | Locust, 10 người dùng, 50 request/giây, 30 giây |
| 1 | p95 của `/predict` | ... ms | ... | Như trên |
```

Lấy mã commit bằng `git rev-parse --short HEAD`, sau khi đã commit code ở Bước 9. Luôn ghi điều kiện đo, vì p95 không kèm mức tải thì không so sánh được.

### 8.2. Ghi chú

```bash
cd ~/AI-OPS-LAB
cp docs/templates/daily-note.md notes/day-01.md
```

Trong mục trả lời câu hỏi, viết 5 câu về khác nhau giữa MLOps và LLMOps. Dùng bảng này làm ý, rồi viết bằng lời của bạn:

| | MLOps | LLMOps |
|---|---|---|
| Bạn thường làm gì với model | Tự train từ dữ liệu của mình | Dùng model có sẵn, chỉnh bằng prompt, RAG hoặc fine-tune |
| Quản lý phiên bản | Code, dữ liệu, model | Thêm prompt, kho tài liệu, tên và phiên bản model của provider |
| Chấm chất lượng | Một con số rõ ràng như MAE | Câu trả lời là văn bản, cần golden set, người chấm hoặc LLM judge |
| Chi phí | Chủ yếu lúc train và chạy máy chủ | Theo token của từng request |
| Lỗi riêng | Drift, data leakage | Bịa thông tin, prompt injection |

<details>
<summary>Ví dụ 5 câu</summary>

1. MLOps thường quản lý model tự train, còn LLMOps thường quản lý hệ thống xây quanh một model có sẵn.
2. Vì vậy, thứ hay thay đổi nhất trong LLMOps là prompt và tài liệu, không phải trọng số của model.
3. Model dự báo taxi chấm được bằng MAE, còn câu trả lời của LLM cần golden set và cách chấm riêng.
4. Chi phí của LLM tăng theo số token, nên phải theo dõi chi phí của từng request.
5. Cả hai vẫn cần chung nền tảng: CI, deploy, rollback, log và metric.

</details>

## Bước 9: Mở PR

```bash
cd ~/AI-OPS-LAB
make format
make check
git add -A
git status
```

Đọc danh sách của `git status` trước khi commit. Phải có `uv.lock`, vì CI cài bằng `--locked`. Không được có `.env`, `artifacts/` hay `data/raw/`.

```bash
git commit -m "feat: thêm metric, log JSON và load test"
git rev-parse --short HEAD
```

Điền mã vừa in ra vào `docs/metrics.md`, rồi commit phần ghi chú và đẩy lên:

```bash
git add docs/metrics.md notes/day-01.md
git commit -m "docs: ghi số đo và ghi chú ngày 1"
git push -u origin day-01
gh pr create --web
```

Trên trang PR, điền `Closes #1` ở dòng đầu, rồi các mục trong mẫu. Chờ CI xanh, tự đọc lại toàn bộ diff, rồi merge. Issue Ngày 1 sẽ tự đóng.

## Bước 10: Chuẩn bị cho các ngày sau

Làm sớm vì có việc phải chờ người khác duyệt.

1. **AIOps Peach:** đăng nhập [aiops.devopsforpeach.dev](https://aiops.devopsforpeach.dev/) và gửi yêu cầu mở quyền.
2. **Tài khoản cloud:** cần cho ngày 3. Bật xác thực hai lớp cho tài khoản gốc, rồi đặt ngân sách nhỏ kèm email cảnh báo. Với AWS, xem [Creating a cost budget](https://docs.aws.amazon.com/cost-management/latest/userguide/create-cost-budget.html). Cảnh báo chỉ báo tin, không tự tắt máy, nên dùng xong vẫn phải xóa tài nguyên.
3. **API key của một LLM provider:** cần từ ngày 8. Đặt giới hạn chi tiêu trong trang quản lý. Để key trong `.env`, không commit và không dán vào chat.
4. **`docs/baseline.md`:** chấm cột Ngày 1 từ 0 đến 3. Chỉ cho 3 khi bạn tự làm và tự sửa lỗi được mà không cần hướng dẫn. Điểm thấp là bình thường, vì cột này để so với ngày 15.
5. **`docs/learning-contract.md`:** điền lý do của riêng bạn, số giờ mỗi ngày và khung giờ cố định. Phần project để trống tới sau ngày 15.

## Lỗi hay gặp

| Thấy | Cách xử lý |
|---|---|
| `uv: command not found` | Đóng terminal, mở lại |
| `make train` lỗi mạng | Chạy lại, file đã tải xong không bị tải lại |
| `Address already in use` | Tắt API đang chạy ở terminal khác bằng Ctrl+C |
| `missing separator` khi chạy `make` | Dòng lệnh trong `Makefile` phải bắt đầu bằng Tab |
| `Duplicated timeseries in CollectorRegistry` | Counter hoặc Histogram bị tạo hai lần. Khai báo ở đầu file, ngoài hàm |
| `FileNotFoundError: artifacts/model.joblib` | Chưa chạy `make train`, hoặc đang chạy `uvicorn` ngoài thư mục `labs/ml-platform` |
| `make setup` hoặc CI báo lockfile cũ | Chạy `uv lock` trong `labs/ml-platform`, rồi commit `uv.lock` |

---

[← Lý thuyết](2-theory.md) · [Ngày 1](README.md) · [Roadmap](../../ROADMAP.md) · [Dự án nhỏ →](4-mini-project.md) · [Ngày 2 →](../day-02/README.md)
