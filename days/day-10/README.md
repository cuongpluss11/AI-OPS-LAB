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

## Thực hành trong project

**Nỗi đau: Trợ lý chậm, nhưng chậm ở bước nào?.** Người dùng than câu trả lời mất 6 giây. Bạn đoán do LLM, đổi sang model nhỏ hơn, và vẫn 6 giây. Bạn vừa tối ưu nhầm chỗ.

[Làm bài này](2-practice.md) trong project [Trợ lý tài liệu database](../../projects/02-knowledge-assistant.md), khoảng 3 giờ:

1. Làm theo cách dễ nhất.
2. Để nó hỏng và ghi lại con số.
3. Chữa, hiểu vì sao cách chữa có tác dụng.
4. Phá lại đúng kiểu cũ, so trước với sau.

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- `notes/pains.md` có số trước và sau của nỗi đau hôm nay.
- Trả lời được bằng lời của mình: *Trace của một request LLM cần những span nào?*

## Tra cứu thêm

- [Langfuse docs](https://langfuse.com/docs)
- [LLM Zoomcamp 5: Monitoring](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/05-monitoring)
- [Quy ước OTel cho GenAI](https://github.com/open-telemetry/semantic-conventions-genai)

---

[← Ngày 9](../day-09/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 11 →](../day-11/README.md)
