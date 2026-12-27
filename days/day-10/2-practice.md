# Thực hành Ngày 10: Tracing

Phần 3: LLMOps · Đọc [lý thuyết](1-theory.md) trước · Cách làm việc với AI: xem [ROADMAP](../../ROADMAP.md#học-với-ai-mà-vẫn-hiểu-bản-chất)

| Bước | Việc | Phần | Thời gian ước lượng |
| --- | --- | --- | --- |
| [1](#bước-1-api-ask) | API `/ask` | Lõi | 45 phút |
| [2](#bước-2-tạo-span) | Tạo span bằng OpenTelemetry | Lõi | 60 phút |
| [3](#bước-3-gửi-tới-langfuse) | Gửi tới Langfuse | Lõi | 45 phút |
| [4](#bước-4-phá) | Phá | Lõi | 30 phút |
| [5](#bước-5-mở-rộng) | Che PII, dashboard, phản hồi | Mở rộng | 90 phút |

## Bước 1: API `/ask`

**Giao cho AI:**

> Bọc `assistant.answer` bằng FastAPI: `POST /ask` nhận `question`, tối đa 500 ký tự, trả `answer`, `citations`, `refused`, `trace_id`. Dùng lại cách ghi log JSON và metric của `labs/ml-platform`. Lỗi từ nhà cung cấp thì trả 502 hoặc 504, không trả 500. Test dùng LLM giả.

**Phải giải thích được:** vì sao 502 và 504 mà không phải 500? Vì sao giới hạn 500 ký tự?

## Bước 2: Tạo span

**Tự vẽ cây span trước**, ghi mỗi span cần thuộc tính gì, rồi so với bảng trong bài lý thuyết.

**Giao cho AI:**

> Thêm OpenTelemetry vào `/ask` theo cây span này: [dán cây của bạn]. Dùng tên thuộc tính theo quy ước GenAI của OTel, gom vào một file. Span retrieval có id và điểm từng đoạn. Span LLM có tên model, token vào, token ra, chi phí. Lỗi thì đánh dấu span là lỗi. Mặc định in trace ra màn hình, đặt biến môi trường thì gửi qua OTLP. Hệ thống trace sập thì `/ask` vẫn phải trả lời bình thường.

**Kiểm tra:** gọi một lần, xem trace in ra màn hình. Tổng thời gian các span con phải gần bằng span cha. Còn hụt nhiều thì có một bước bạn chưa đo.

## Bước 3: Gửi tới Langfuse

Tạo tài khoản và project trên [Langfuse Cloud](https://langfuse.com/), hoặc tự chạy bằng Docker. Langfuse nhận trace theo chuẩn OTel. Lấy địa chỉ và cách đăng nhập trong [tài liệu của họ](https://langfuse.com/integrations/native/opentelemetry), key để trong `.env`.

**Kiểm tra:** chạy cả golden set, rồi trên giao diện:

1. Tìm request chậm nhất. Chậm ở span nào?
2. Tìm request đắt nhất. Vì sao nó đắt?
3. Mở một câu trả lời sai. Chỉ dựa vào trace, nói lỗi ở retrieval hay model.

Đối chiếu tổng chi phí trong Langfuse với trang thanh toán của nhà cung cấp. Lệch thường là do bảng giá trong code đã cũ.

## Bước 4: Phá

1. **Tìm kiếm chậm:** nhờ một người khác, hoặc nhờ AI, thêm 3 giây vào **một bước mà bạn không biết trước**. Chỉ dùng trace để chỉ ra bước đó. Bấm giờ.
2. **Trace sập:** đổi địa chỉ OTLP thành một cổng không có ai nghe. `/ask` phải vẫn trả lời, và không chậm đi.

## Bước 5: Mở rộng

- **Che PII.** Giao cho AI: che số điện thoại Việt Nam và email trong câu hỏi, câu trả lời và thông báo lỗi trước khi xuất trace và log. Viết test với các dạng `0912 345 678`, `+84912345678`, `0912.345.678`. Test phải kiểm tra cả một trace có lỗi, vì PII hay lọt qua traceback. Đừng che nhầm số tiền `30.000 đồng`. Dùng số giả khi thử.
- **Dashboard:** p95 tổng, p95 TTFT, chi phí mỗi giờ. Muốn đo TTFT thì phải bật streaming.
- **Nút thích, không thích:** gắn với `trace_id`. Câu bị chê là nguồn câu hỏi tốt nhất cho golden set.

## Ghi lại

Trong `docs/metrics.md`: p95, TTFT, token và chi phí mỗi câu hỏi, thời gian tìm ra bước chậm. Trong `notes/day-10.md`: trace của một request LLM cần những span nào?

## Lỗi hay gặp

| Thấy | Nguyên nhân thường gặp |
| --- | --- |
| Không thấy trace nào | Tiến trình tắt trước khi gửi xong. Gọi flush khi tắt |
| Span con thành trace riêng | Mất context khi chạy trong thread hoặc tác vụ nền |
| Chi phí bằng 0 | Tên model không khớp với bảng giá |
| Lỗi 401 khi gửi | Sai key, hoặc sai khu vực của Langfuse |

---

[← Lý thuyết](1-theory.md) · [Ngày 10](README.md) · [Ngày 11 →](../day-11/README.md)
