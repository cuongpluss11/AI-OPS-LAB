# Lý thuyết Ngày 10: Tracing

Phần 3: LLMOps · Đọc xong thì làm [trắc nghiệm trên web](README.md#trắc-nghiệm-và-thực-hành-trên-web) · Khoảng 1 giờ, theo ước lượng

Hôm nay xoay quanh một câu hỏi: **một câu trả lời sai hoặc chậm đã đi qua năm bước, bước nào có lỗi?** Log cho từng mẩu, metric cho con số tổng. Trace cho bạn **cả câu chuyện của một request**.

## 1. Ba loại dữ liệu quan sát

| | Trả lời câu hỏi | Ví dụ |
| --- | --- | --- |
| **Metric** | Có vấn đề không? | p95 tăng từ 2 lên 6 giây |
| **Trace** | Ở bước nào? | Bước tìm kiếm mất 4 giây |
| **Log** | Vì sao? | "connection pool exhausted" |

Đi theo đúng thứ tự đó khi có sự cố: metric báo, trace khoanh vùng, log giải thích.

## 2. Trace và span

- **Span** là một việc có giờ bắt đầu và giờ kết thúc.
- **Trace** là cây các span của một request.

```text
ask                          2.450 ms
├── retrieval                  180 ms    k=3, ids=[...]
├── llm.generate             2.200 ms    model, 1.480 token vào, 190 token ra
└── check_citations              2 ms    ok
```

Nhìn vào cây này, bạn biết ngay tối ưu tìm kiếm là vô ích: nó chỉ chiếm 7% thời gian.

Mọi span trong một trace mang chung một `trace_id`. Nó giống `request_id` ở Ngày 1, nhưng có thêm quan hệ cha con. Khi gọi sang service khác, `trace_id` đi theo trong header, nên trace nối được qua nhiều service. Việc đó gọi là **context propagation**.

**OpenTelemetry (OTel)** là chuẩn chung để tạo trace. Code của bạn viết theo OTel, còn gửi tới Langfuse, Jaeger hay nơi khác chỉ là đổi cấu hình.

## 3. Span của LLM cần ghi gì

| Span | Ghi |
| --- | --- |
| Gốc | Câu hỏi đã che thông tin cá nhân, phiên bản prompt, kết quả cuối |
| Retrieval | Loại tìm kiếm, k, **id các đoạn và điểm** |
| LLM | Tên model, token vào, token ra, chi phí, lý do dừng |
| Kiểm tra đầu ra | Đạt hay không, vì sao |

**Id các đoạn tìm được** là thứ giá trị nhất. Có nó, bạn áp dụng được bảng "lỗi ở retrieval hay generation" của Ngày 9 cho một request thật.

OTel có [quy ước đặt tên cho GenAI](https://github.com/open-telemetry/semantic-conventions-genai), ví dụ `gen_ai.request.model`, `gen_ai.usage.input_tokens`. Dùng đúng tên thì công cụ tự hiểu và tự vẽ biểu đồ. Quy ước này còn đang thay đổi, nên gom tên vào một chỗ trong code.

## 4. Độ trễ của LLM khác API thường

- **TTFT** (time to first token): từ lúc hỏi tới lúc chữ đầu tiên hiện ra.
- **Tổng thời gian:** tới chữ cuối cùng.

Trả chữ dần dần (**streaming**) không làm tổng thời gian ngắn đi, nhưng người dùng thấy nhanh hơn hẳn vì chỉ phải đợi TTFT. Câu trả lời càng dài thì tổng thời gian càng lâu, nên muốn nhanh thì cách rẻ nhất là **bảo nó trả lời ngắn lại**.

## 5. Trace là nơi dễ lộ dữ liệu nhất

Trace chứa nguyên câu hỏi của người dùng, và họ gõ đủ thứ: số điện thoại, email, địa chỉ. Trace lại thường gửi sang bên thứ ba và nhiều người trong công ty xem được.

Quy tắc: **che trước khi dữ liệu rời khỏi tiến trình.** Che ở phía máy chủ nhận thì đã muộn. Che cả câu hỏi lẫn câu trả lời, và cả log lỗi.

Che bằng regex bắt được số điện thoại và email dạng thường gặp, nhưng không bắt được tên người, hay "không chín một hai...". Vì vậy vẫn cần thêm: giữ trace trong thời gian ngắn, và giới hạn người xem.

## 6. Sampling

Giữ mọi trace thì tốn. Thường người ta giữ **tất cả trace bị lỗi hoặc chậm** và một phần trace bình thường. Muốn chọn theo kết quả thì phải đợi trace xong mới quyết định, gọi là **tail sampling**. Quyết định ngay từ đầu, gọi là head sampling, đơn giản hơn nhưng dễ vứt mất đúng cái cần xem. Trong lab, giữ hết.

## 7. Công nghệ trong bài

### OpenTelemetry: tách việc ghi khỏi nơi xem

**Chữa nỗi đau:** code dính chặt vào một công cụ, muốn đổi thì phải sửa mọi nơi.

| Phần | Vai trò |
| --- | --- |
| **SDK** | Tạo span trong code |
| **Exporter** | Gửi span đi, hoặc in ra màn hình |
| **OTLP** | Giao thức gửi chung. Nơi nhận nào hỗ trợ thì đều dùng được |
| **Collector** | Trạm trung chuyển, không bắt buộc. Lọc và chia trace tới nhiều nơi |

Span được gom rồi gửi theo lô ở nền, từ đó có hai hệ quả:

- Nơi nhận sập thì `/ask` vẫn chạy bình thường. Đây là điều phải kiểm tra thật.
- Chương trình ngắn tắt trước khi gửi xong thì **mất trace**. Phải gọi flush trước khi thoát.

**Bẫy:** chuyển việc sang luồng khác hoặc tác vụ nền mà không mang theo context thì span con thành một trace rời.

### Langfuse: nơi xem trace dành cho LLM

Jaeger cũng vẽ được cây span. Langfuse thêm những thứ riêng cho LLM: token, chi phí, phiên bản prompt, điểm chấm, và gom câu bị chê thành bộ dữ liệu. Nó mã nguồn mở, có bản cloud và bản tự chạy, và nhận trace theo [OTLP](https://langfuse.com/integrations/native/opentelemetry).

Chi phí hiện ra là **ước tính** theo bảng giá và tên model. Tên không khớp thì chi phí bằng 0. Thỉnh thoảng đối chiếu với trang thanh toán thật.

### Mã lỗi của `/ask`

| Mã | Nghĩa |
| --- | --- |
| **500** | Code của bạn hỏng |
| **502** | Nhà cung cấp trả lỗi |
| **504** | Nhà cung cấp quá lâu không trả lời |

Trả đúng mã thì nhìn metric là biết nên gọi ai. Trả 500 cho mọi thứ thì bạn đi tìm lỗi trong code của mình trong khi lỗi ở nơi khác.

### Che dữ liệu: vài chi tiết hay sót

Cùng một số điện thoại có thể viết `0912 345 678`, `0912.345.678` hoặc `+84912345678`. Dữ liệu cá nhân còn hay lọt qua **thông báo lỗi**, vì traceback in kèm đầu vào. Ngược lại, đừng che nhầm `30.000 đồng`. Luôn test cả hai chiều.

## Tự kiểm tra

1. Vì sao có metric và log rồi mà vẫn cần trace?
2. Vì sao phải ghi id các đoạn vào span?
3. Streaming có làm câu trả lời xong sớm hơn không?
4. Che số điện thoại nên đặt ở đâu?
5. Trace cho thấy LLM mất 2,2 trên 2,45 giây. Kể hai cách giảm.

<details>
<summary>Đáp án</summary>

1. Metric là số tổng, log là từng mẩu rời. Trace nối các bước của cùng một request và cho biết bước nào lâu.
2. Để biết model đã nhìn thấy gì. Không có nó thì không phân biệt được lỗi retrieval với lỗi model.
3. Không. Nó chỉ làm chữ đầu tiên hiện sớm hơn.
4. Trong ứng dụng, trước khi gửi trace đi.
5. Bắt trả lời ngắn hơn, dùng model nhỏ hơn, hoặc cache câu hỏi trùng.

</details>

---

[Ngày 10](README.md) · [Tiếp: trắc nghiệm trên web →](README.md#trắc-nghiệm-và-thực-hành-trên-web)
