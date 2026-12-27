# Ngày 1: API, log, metric

Phần 1: Nền tảng Ops · Tick tiến độ ở [issue #1](https://github.com/cuongpluss11/AI-OPS-LAB/issues/1)

**Mục tiêu:** Hiểu Ops là gì, API hoạt động ra sao, và làm sao biết nó còn tốt.

## Lý thuyết

1. [Ops là gì?](0-ops.md) DevOps, MLOps, LLMOps và các từ cơ bản.
2. [REST API](1-rest.md) URL, method, mã trạng thái. Quen rồi thì bỏ qua.
3. [API, log, metric](2-theory.md) Baseline, middleware, p95.

## Trắc nghiệm và thực hành trên web

Làm thẳng trên trình duyệt, không cần cài gì. Phần này cần đăng nhập.

| Bài | Nội dung | Đọc | Làm |
|---|---|---|---|
| DevOps và CI/CD | Ops là gì, vòng đời từ code tới vận hành | [Bài đọc](https://devopsforpeach.dev/learn/devops-cicd/devops-overview/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#devops-cicd-devops-overview) |
| Nền tảng observability | Golden signals, label và cardinality | [Bài đọc](https://devopsforpeach.dev/learn/observability/foundations/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#observability-foundations) |
| Prometheus và Grafana | Counter, histogram, PromQL | [Bài đọc](https://devopsforpeach.dev/learn/observability/prometheus-grafana/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#observability-prometheus-grafana) |
| Linux cơ bản | File, thư mục, quyền. Quen rồi thì bỏ qua | [Bài đọc](https://devopsforpeach.dev/learn/linux/linux-basics/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#linux-linux-basics) |

**Sửa máy hỏng:** mỗi bài là một máy Linux chạy ngay trong trình duyệt.

- [port-squatter](https://devopsforpeach.dev/challenges/port-squatter/): Một tiến trình chiếm cổng 8080, tắt rồi lại hiện.
- [leaky-env](https://devopsforpeach.dev/challenges/leaky-env/): Đưa mật khẩu viết cứng ra file cấu hình.

## Thực hành trong project

**Nỗi đau: API báo lỗi cho người dùng mà bạn không biết gì.** Một người nhắn: "Trợ lý của bạn hỏng rồi". Bạn thử thì vẫn chạy. Họ hỏi câu gì, lúc nào, lỗi ra sao? Không ai biết. Hôm nay bạn sẽ ở đúng tình huống đó.

[Làm bài này](3-practice.md) trong project [Trợ lý tài liệu database](../../projects/02-knowledge-assistant.md), khoảng 3 giờ:

1. Làm theo cách dễ nhất.
2. Để nó hỏng và ghi lại con số.
3. Chữa, hiểu vì sao cách chữa có tác dụng.
4. Phá lại đúng kiểu cũ, so trước với sau.

Muốn hiểu sâu REST, FastAPI và design pattern thì làm thêm [dự án nhỏ Mini ByteMe](4-mini-project.md).

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- `notes/pains.md` có số trước và sau của nỗi đau hôm nay.
- Trả lời được bằng lời của mình: *MLOps và LLMOps khác nhau ở đâu? Viết 5 câu*

## Tra cứu thêm

- [FastAPI: Middleware](https://fastapi.tiangolo.com/tutorial/middleware/)

---

[Roadmap](../../ROADMAP.md) · [Ngày 2 →](../day-02/README.md)
