# Ngày 10: Tracing

Phần 3: LLMOps · Tick tiến độ ở [issue #10](https://github.com/cuongpluss11/AI-OPS-LAB/issues/10)

**Mục tiêu:** Mở một câu trả lời sai và thấy ngay bước gây lỗi.

## Lý thuyết

Đọc [lý thuyết](1-theory.md), khoảng 1 giờ. Đóng bài lại, tự trả lời phần **Tự kiểm tra** ở cuối.

## Trắc nghiệm và thực hành trên web

Làm thẳng trên trình duyệt, không cần cài gì. Phần này cần đăng nhập, riêng [AIOps Peach](https://aiops.devopsforpeach.dev/) còn phải gửi yêu cầu và chờ duyệt. Chưa được duyệt thì vẫn mở được cột Đọc.

| Bài | Nội dung | Đọc | Làm |
|---|---|---|---|
| Tracing với OpenTelemetry | Trace, span, truyền ngữ cảnh | [Bài đọc](https://devopsforpeach.dev/learn/observability/tracing-otel/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#observability-tracing-otel) |
| Observability cho LLM | Langfuse và LangSmith | [Bài đọc](https://aiops.devopsforpeach.dev/learn/llmops/llmops-observability/) | [Trắc nghiệm, thực hành](https://aiops.devopsforpeach.dev/#llmops-llmops-observability) |

**Sửa máy hỏng:** mỗi bài là một máy Linux chạy ngay trong trình duyệt.

- [latency-hunt](https://devopsforpeach.dev/challenges/latency-hunt/): Tìm endpoint lỗi trong access log, tính tỷ lệ lỗi.

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- Trả lời được bằng lời của mình: *Trace của một request LLM cần những span nào?*

## Làm trên repo, không bắt buộc

Phần này chạy trên máy bạn. Để dành tới khi project cần. Cách làm từng bước: [thực hành](2-practice.md).

<details>
<summary>Danh sách việc</summary>

**Phần lõi**

- Bọc hệ thống bằng API `/ask`.
- Tạo span cho retrieval và gọi LLM, gửi tới Langfuse.
- Ghi token, chi phí và độ trễ của từng request.

**Phá và đo**

- **Phá:** Thêm 3 giây vào bước retrieval. Xem trace có chỉ ra đúng bước chậm không.
- **Đo**, ghi vào `docs/metrics.md`: p95, thời gian tới token đầu tiên, token và chi phí mỗi câu hỏi.

**Mở rộng**

- Che số điện thoại và email trước khi ghi trace.
- Dashboard: p95, thời gian tới token đầu tiên, chi phí.
- Thêm nút thích hoặc không thích, gắn với trace.

</details>

## Tra cứu thêm

- [Langfuse docs](https://langfuse.com/docs)
- [LLM Zoomcamp 5: Monitoring](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/05-monitoring)
- [Quy ước OTel cho GenAI](https://github.com/open-telemetry/semantic-conventions-genai)

---

[← Ngày 9](../day-09/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 11 →](../day-11/README.md)
