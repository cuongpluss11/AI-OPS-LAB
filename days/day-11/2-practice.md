# Thực hành Ngày 11: Gateway, độ tin cậy, chi phí

Phần 3: LLMOps · Đọc [lý thuyết](1-theory.md) trước · Cách làm việc với AI: xem [ROADMAP](../../ROADMAP.md#học-với-ai-mà-vẫn-hiểu-bản-chất)

| Bước | Việc | Phần | Thời gian ước lượng |
| --- | --- | --- | --- |
| [1](#bước-1-gọi-qua-litellm-có-dự-phòng) | Gọi qua LiteLLM, có dự phòng | Lõi | 75 phút |
| [2](#bước-2-đặt-giới-hạn) | Đặt giới hạn | Lõi | 45 phút |
| [3](#bước-3-cost-model) | Cost model | Lõi | 40 phút |
| [4](#bước-4-phá) | Phá: cắt nhà cung cấp chính | Lõi | 40 phút |
| [5](#bước-5-mở-rộng) | Cache, routing | Mở rộng | 90 phút |

## Bước 1: Gọi qua LiteLLM, có dự phòng

**Tự tính trước:** người dùng chờ tối đa 15 giây. Bạn chia cho timeout, số lần thử lại và model dự phòng thế nào? Viết ra giấy.

**Giao cho AI:**

> Thay lời gọi LLM trong `labs/llm-assistant` bằng LiteLLM Router. Model chính và dự phòng thuộc hai nhà cung cấp khác nhau, lấy từ cấu hình. Dùng ngân sách thời gian này: [dán phép chia của bạn]. Chỉ retry với 429, 5xx và timeout. Tắt retry của SDK bên dưới để không bị nhân số lần gọi. Cả hai model đều lỗi thì trả về danh sách đoạn tài liệu liên quan kèm lời xin lỗi, mã 200 và `degraded: true`. Trace ghi rõ model nào đã trả lời và đã thử mấy lần. Khóa phiên bản LiteLLM trong `uv.lock`.

**Kiểm tra:** test với LLM giả cho các trường hợp: chính ổn; chính lỗi 500 rồi dự phòng trả lời; chính treo; lỗi 401 thì không retry; cả hai lỗi. **Đếm số lời gọi thật** trong từng trường hợp.

Chạy golden set trên **riêng model dự phòng** và ghi điểm lại.

**Phải giải thích được:** chỉ có một nhà cung cấp thì dự phòng bằng gì? Gợi ý: một model nhỏ chạy tại máy, hoặc dùng thẳng nấc cuối là trả tài liệu.

## Bước 2: Đặt giới hạn

**Giao cho AI:**

> Thêm giới hạn cho `/ask`: `max_tokens` cho câu trả lời, số request mỗi phút theo IP hoặc key, ngân sách USD theo ngày cho cả hệ thống. Vượt số request thì trả 429 kèm `Retry-After`. Hết ngân sách thì chuyển sang chế độ trả tài liệu. Kiểm tra ngân sách trước khi gọi, cộng dồn chi phí sau khi gọi. Có metric cho số tiền đã dùng trong ngày.

Nếu dùng LiteLLM proxy thì nó có sẵn [ngân sách theo key và theo người dùng](https://docs.litellm.ai/docs/proxy/budgets), nhưng cần một database.

**Phải giải thích được:** 50 request cùng tới lúc ngân sách còn 0,01 USD thì sao? Vượt một chút có chấp nhận được không?

## Bước 3: Cost model

Tự làm, theo `docs/templates/cost-model.md`. Lấy số token trung bình **thật** từ trace Ngày 10 và giá từ trang của nhà cung cấp, ghi kèm ngày xem giá. Tính cho 1.000 câu hỏi mỗi ngày, rồi trả lời:

1. Khoản nào lớn nhất: token vào hay token ra?
2. Đổi k từ 3 xuống 2 thì tiết kiệm bao nhiêu, và hit rate mất bao nhiêu?
3. Lượng dùng tăng gấp 10 thì cái gì gãy trước: tiền hay hạn mức request?

## Bước 4: Phá

1. Chạy Locust vào `/ask` ở mức thấp, 1 đến 2 request mỗi giây, dùng LLM giả hoặc ngân sách rất nhỏ.
2. Đang chạy thì đổi địa chỉ của nhà cung cấp chính sang một cổng không có ai nghe. Ghi: bao nhiêu request lỗi, p95 đổi ra sao, chuyển sang dự phòng mất bao lâu.
3. Làm lại, nhưng lần này nhà cung cấp chính **treo** 60 giây thay vì từ chối. So hai lần. Lần nào người dùng khổ hơn?
4. Khôi phục. Hệ thống có tự quay về model chính không, sau bao lâu?

## Bước 5: Mở rộng

- **Cache:** giao cho AI cache câu trùng sau khi chuẩn hóa chữ hoa, khoảng trắng. Hết hạn sau 1 giờ, khóa gồm phiên bản prompt, model và mã băm của `data/kb`. Test: sửa một file trong `data/kb` thì cache cũ không được dùng nữa. Không cache câu trả lời `degraded`.
- **Routing:** câu ngắn và có điểm tìm kiếm cao thì dùng model nhỏ. Chạy golden set và lập bảng: chi phí giảm bao nhiêu, sai thêm mấy câu?

## Ghi lại

Trong `docs/metrics.md`: chi phí mỗi 1.000 request, tỷ lệ cache trúng, số request lỗi lúc cắt nhà cung cấp. Trong `notes/day-11.md`: retry có thể làm sự cố nặng hơn như thế nào?

## Liên hệ với môn Kiến trúc phần mềm

Retry, Circuit Breaker, Throttling, Gateway Routing, Gateway Offloading đều xuất hiện trong bài này. Làm xong là có ví dụ của chính mình để kể khi thi vấn đáp.

## Lỗi hay gặp

| Thấy | Nguyên nhân thường gặp |
| --- | --- |
| Số lời gọi nhiều hơn dự tính | Cả SDK lẫn Router cùng retry |
| Không bao giờ chuyển sang dự phòng | Tên trong `fallbacks` không khớp `model_name` |
| Chuyển dự phòng nhưng rất chậm | Timeout một lần gọi quá dài, thử lại hết rồi mới chuyển |
| Dự phòng trả lời sai định dạng | Prompt hoặc structured output chưa thử với model đó |

---

[← Lý thuyết](1-theory.md) · [Ngày 11](README.md) · [Ngày 12 →](../day-12/README.md)
