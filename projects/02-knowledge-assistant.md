# Project 2: Trợ lý tài liệu database

Tư vấn chọn DBMS cho sinh viên và công ty nhỏ, và trả lời câu hỏi kỹ thuật dựa trên tài liệu chính thức, có trích dẫn.

**Code:** [cuongpluss11/db-docs-assistant](https://github.com/cuongpluss11/db-docs-assistant).

**Bắt đầu từ đây:** [đặc tả đầy đủ](https://github.com/cuongpluss11/db-docs-assistant/blob/main/docs/spec.md).

**Vì sao chọn chủ đề này:** bạn đã benchmark TiDB trong repo DBMS, nên bạn tự viết được golden set và biết câu trả lời nào sai. Kiểm tra giấy phép tài liệu trước khi đưa vào repo public.

## Yêu cầu

- [ ] pgvector, hybrid search và rerank. Mỗi bước có số đo riêng.
- [ ] Golden set 100 câu tự viết, có đáp án mẫu, đoạn đúng và câu ngoài tài liệu.
- [ ] Đo hit rate, MRR, faithfulness, relevancy, context precision và recall.
- [ ] Prompt có phiên bản, eval gate trong CI, canary và rollback prompt.
- [ ] Tracing, dashboard độ trễ, token, chi phí, tỷ lệ lỗi.
- [ ] Gateway có model dự phòng, giới hạn request và ngân sách.
- [ ] Threat model, guardrail, red-team report.

## Tính năng tư vấn chọn DBMS

Xem [đặc tả](https://github.com/cuongpluss11/db-docs-assistant/blob/main/docs/spec.md) và [ghi chú tư vấn DBMS](02-dbms-advisor.md). Làm ở mốc 4A và 4B.

## SLO

Xem [yêu cầu vận hành](https://github.com/cuongpluss11/db-docs-assistant/blob/main/docs/spec.md#13-yêu-cầu-vận-hành) trong đặc tả.

## Nghiệm thu

1. Chọn một câu trả lời sai, tìm nguyên nhân bằng trace, sửa, thêm test hồi quy.
2. Chèn lệnh độc hại vào tài liệu, hệ thống không làm theo.
3. Tắt provider chính, người dùng vẫn được trả lời.
4. Rubric từ 10/16.

## Muốn đi xa hơn

Chọn một: cache theo ngữ nghĩa, fine-tune model nhỏ để định tuyến câu hỏi, hoặc vLLM cho một phần traffic.

## Mẫu dòng CV

> Xây trợ lý RAG cho tài liệu PostgreSQL và TiDB với eval gate trong CI. Tăng hit rate@5 từ [a] lên [b] trên 100 câu tự viết, chi phí [c] USD mỗi câu, p95 [d] giây.
