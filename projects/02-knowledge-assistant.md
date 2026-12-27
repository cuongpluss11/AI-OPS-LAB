# Project 2: Trợ lý tài liệu database

Trả lời câu hỏi kỹ thuật dựa trên tài liệu chính thức của PostgreSQL và TiDB, có trích dẫn.

**Vì sao chọn chủ đề này:** bạn đã benchmark TiDB trong repo DBMS, nên bạn tự viết được golden set và biết câu trả lời nào sai. Kiểm tra giấy phép tài liệu trước khi đưa vào repo public.

## Yêu cầu

- [ ] pgvector, hybrid search và rerank. Mỗi bước có số đo riêng.
- [ ] Golden set 100 câu tự viết, có đáp án mẫu, đoạn đúng và câu ngoài tài liệu.
- [ ] Đo hit rate, MRR, faithfulness, relevancy, context precision và recall.
- [ ] Prompt có phiên bản, eval gate trong CI, canary và rollback prompt.
- [ ] Tracing, dashboard độ trễ, token, chi phí, tỷ lệ lỗi.
- [ ] Gateway có model dự phòng, giới hạn request và ngân sách.
- [ ] Threat model, guardrail, red-team report.

## Tính năng mở rộng: tư vấn chọn DBMS

Khách kể về dự án của họ, trợ lý hỏi thêm phần còn thiếu rồi đề xuất một DBMS, kèm lý do, cái giá phải trả và các dự án thật tương tự. Xem [bản mô tả](02-dbms-advisor.md). Triển khai sau mốc 4, khi tìm kiếm và cách chấm câu trả lời đã ổn.

- [ ] Hỏi lại khi thiếu thông tin, không tự đoán.
- [ ] Loại hệ không phù hợp bằng luật trong code, trước khi LLM so sánh.
- [ ] Kho dự án có sẵn để tra cứu, mỗi dự án có nguồn, năm và người viết.
- [ ] Bộ 30 tình huống chấm, thắng baseline "luôn trả lời PostgreSQL".

## SLO gợi ý

| Chỉ số | Mục tiêu |
|---|---|
| Thời gian tới token đầu tiên, p95 | dưới 1,5 giây |
| Faithfulness | trên 0,85 |
| Chi phí mỗi câu hỏi | dưới 0,01 USD |
| Tỷ lệ lỗi | dưới 1% |

## Nghiệm thu

1. Chọn một câu trả lời sai, tìm nguyên nhân bằng trace, sửa, thêm test hồi quy.
2. Chèn lệnh độc hại vào tài liệu, hệ thống không làm theo.
3. Tắt provider chính, người dùng vẫn được trả lời.
4. Rubric từ 10/16.

## Muốn đi xa hơn

Chọn một: cache theo ngữ nghĩa, fine-tune model nhỏ để định tuyến câu hỏi, hoặc vLLM cho một phần traffic.

## Mẫu dòng CV

> Xây trợ lý RAG cho tài liệu PostgreSQL và TiDB với eval gate trong CI. Tăng hit rate@5 từ [a] lên [b] trên 100 câu tự viết, chi phí [c] USD mỗi câu, p95 [d] giây.
