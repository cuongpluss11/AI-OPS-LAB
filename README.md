# ai-ops-lab

[![CI](https://github.com/cuongpluss11/AI-OPS-LAB/actions/workflows/ci.yml/badge.svg)](https://github.com/cuongpluss11/AI-OPS-LAB/actions/workflows/ci.yml)

Nơi tôi học MLOps và LLMOps bằng cách xây, đo, phá rồi sửa.

- **[Roadmap](ROADMAP.md)**: đang làm project trợ lý tài liệu database, chia thành 8 mốc. 15 bài lý thuyết MLOps và LLMOps, kèm trắc nghiệm trên web.
- **[Mốc 1](https://github.com/cuongpluss11/AI-OPS-LAB/issues/17)**: bắt đầu từ đây.
- **[Issues](https://github.com/cuongpluss11/AI-OPS-LAB/issues)**: mỗi mốc và mỗi bài một issue.

## Chạy thử

Cần [uv](https://docs.astral.sh/uv/) và Make. Trên Windows thì dùng WSL2.

```bash
make setup   # cài dependency
make check   # lint, test và eval gate, giống CI
make train   # tải dữ liệu taxi (khoảng 14 MB) và train
make serve   # API ở http://localhost:8000/docs
make eval    # chấm retrieval, in ra các câu bị trượt
```

## Có gì trong repo

| Thư mục | Nội dung |
|---|---|
| [days](days) | Mỗi ngày một folder: lý thuyết, trắc nghiệm trên web, và bài thực hành gặp nỗi đau rồi chữa |
| [labs/ml-platform](labs/ml-platform) | Model dự báo nhu cầu taxi và API, dùng cho ngày 1 đến 7 |
| [labs/mini-byteme](labs/mini-byteme) | Khung và test cho dự án nhỏ của ngày 1: REST, FastAPI, design pattern |
| [labs/llm-assistant](labs/llm-assistant) | Tìm kiếm BM25, golden set 33 câu và eval gate, dùng cho ngày 8 đến 14 |
| [labs/drills.md](labs/drills.md) | 12 cách phá hệ thống |
| [projects](projects) | Đề bài và tiêu chí nghiệm thu của ba project cho CV |
| [research](research/README.md) | Lộ trình đọc hiểu hai bài báo cho đề tài nghiên cứu |
| [docs](docs) | Templates, rubric, số đo, tài nguyên, câu hỏi phỏng vấn |

## Làm một mốc

1. Mở issue của mốc. Học lý thuyết và làm trắc nghiệm của các bài ghi trong đó.
2. Giao cho AI viết từng phần nhỏ, tự kiểm tra và giải thích lại. Xem [cách học với AI](ROADMAP.md#học-với-ai-mà-vẫn-hiểu-bản-chất).
3. Vướng khái niệm nào thì quay lại bài lý thuyết của khái niệm đó.
4. Đo, phá, sửa, rồi ghi lại vào issue.
5. Mở PR, CI xanh thì tự đọc lại diff rồi merge.

## Tài liệu hay dùng

[Learning contract](docs/learning-contract.md) · [Tự đánh giá](docs/baseline.md) · [Rubric](docs/rubric.md) · [Tài nguyên](docs/resources.md) · [Câu hỏi phỏng vấn](docs/interview-questions.md) · [Templates](docs/templates)
