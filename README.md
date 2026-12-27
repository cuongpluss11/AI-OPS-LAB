# ai-ops-lab

[![CI](https://github.com/cuongpluss11/AI-OPS-LAB/actions/workflows/ci.yml/badge.svg)](https://github.com/cuongpluss11/AI-OPS-LAB/actions/workflows/ci.yml)

Nơi tôi học MLOps và LLMOps bằng cách xây, đo, phá rồi sửa.

- **[Roadmap](ROADMAP.md)**: 15 ngày thực hành, 28/12/2026 đến 11/01/2027, sau đó là ba project cho CV.
- **[Ngày 1](days/day-01/README.md)**: bắt đầu từ đây.
- **[Issues](https://github.com/cuongpluss11/AI-OPS-LAB/issues)**: mỗi ngày và mỗi project một issue.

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
| [days](days) | Bài của từng ngày |
| [labs/ml-platform](labs/ml-platform) | Model dự báo nhu cầu taxi và API, dùng cho ngày 1 đến 7 |
| [labs/mini-byteme](labs/mini-byteme) | Khung và test cho dự án nhỏ của ngày 1: REST, FastAPI, design pattern |
| [labs/llm-assistant](labs/llm-assistant) | Tìm kiếm BM25, golden set 33 câu và eval gate, dùng cho ngày 8 đến 14 |
| [labs/drills.md](labs/drills.md) | 12 cách phá hệ thống |
| [projects](projects) | Đề bài và tiêu chí nghiệm thu của ba project cho CV |
| [research](research/README.md) | Lộ trình đọc hiểu hai bài báo cho đề tài nghiên cứu |
| [docs](docs) | Templates, rubric, số đo, tài nguyên, câu hỏi phỏng vấn |

## Một ngày học

1. Đọc bài của ngày đó trong [days](days), tạo nhánh `day-XX`.
2. Học tối đa 1 giờ, sau đó đóng lại và tự viết từ trí nhớ.
3. Làm phần lõi, còn giờ thì làm phần mở rộng.
4. Phá theo [drill](labs/drills.md), sửa, ghi số vào [metrics](docs/metrics.md).
5. Mở PR có dòng `Closes #<số issue>`. CI xanh, tự đọc lại diff rồi merge.

## Tài liệu hay dùng

[Learning contract](docs/learning-contract.md) · [Tự đánh giá](docs/baseline.md) · [Rubric](docs/rubric.md) · [Tài nguyên](docs/resources.md) · [Câu hỏi phỏng vấn](docs/interview-questions.md) · [Templates](docs/templates)
