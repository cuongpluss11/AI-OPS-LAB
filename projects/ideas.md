# Project nên làm sau 15 ngày

Ba project xong hẳn, có số đo và chạy được, tốt hơn sáu project dở dang.

## Nên chọn bộ nào?

| Mục tiêu | Ba project, theo thứ tự |
|---|---|
| **LLMOps hoặc AI Platform (khuyên dùng)** | [Trợ lý tài liệu database](02-knowledge-assistant.md) → A. Agent điều tra sự cố database → B. Phục vụ LLM trên Kubernetes |
| MLOps | [ML Platform](01-ml-platform.md) → B → [Trợ lý tài liệu database](02-knowledge-assistant.md) |
| AI Engineer làm sản phẩm | [Trợ lý tài liệu database](02-knowledge-assistant.md) → E. Đọc hóa đơn → [Support Copilot](03-support-copilot.md) |

Bộ đầu tiên hợp với bạn nhất, vì repo DBMS đã có sẵn benchmark, kịch bản gây lỗi và số liệu thật. Ít ứng viên có nền đó khi làm agent.

## A. Agent điều tra sự cố database

Agent đọc metric, log và trạng thái khóa của MySQL hoặc TiDB, rồi đưa ra nguyên nhân kèm bằng chứng. Agent chỉ được đọc. Đề xuất sửa phải có người duyệt.

- **Vì sao đáng làm:** có đáp án đúng để chấm, vì chính bạn là người gây ra lỗi. Phần lớn demo agent không có điều này.
- **Bắt đầu từ:** kịch bản gây lỗi trong repo DBMS. Đó là bài nhóm, nên ghi rõ phần nào của nhóm, phần nào của bạn.
- **Số đo:** tỷ lệ tìm đúng nguyên nhân trên 20 sự cố, thời gian, chi phí mỗi lần, số lần kết luận sai nhưng tự tin.
- **Phải có:** so sánh với một baseline đơn giản, ví dụ luật if-else trên metric.

## B. Phục vụ LLM trên Kubernetes

Chạy một model mở bằng vLLM, có tự co giãn, canary và dashboard.

- **Vì sao đáng làm:** tin tuyển LLMOps của Viettel Cyber Security yêu cầu đúng nhóm này: vLLM, Kubernetes, Helm, tối ưu suy luận.
- **Số đo:** thời gian tới token đầu tiên, token mỗi giây, chi phí mỗi triệu token, so với gọi API.
- **Phải có:** bảng so sánh ít nhất 3 cấu hình (lượng tử hóa, kích thước lô, độ dài ngữ cảnh).
- **Chi phí:** cần thuê GPU theo giờ. Dựng và thử Kubernetes trên máy bằng model nhỏ trước, chỉ bật GPU khi đo.

## C. LLM gateway có kiểm soát chi phí

Một cổng chung cho nhiều ứng dụng: ngân sách theo nhóm, model dự phòng, cache, nhật ký.

- **Vì sao đáng làm:** đây là việc thật của đội platform, và bạn thể hiện được kỹ năng backend.
- **Số đo:** độ trễ cổng thêm vào, phần trăm chi phí giảm, chất lượng khi chuyển sang model nhỏ.
- **Phải có:** giải thích phần nào tự viết, phần nào dùng LiteLLM và vì sao.

## D. Benchmark RAG cho tiếng Việt

So sánh các model embedding, cách tách từ và rerank trên một bộ câu hỏi tiếng Việt bạn công bố.

- **Vì sao đáng làm:** người khác dùng lại được, và là chủ đề tốt để viết blog.
- **Số đo:** hit rate, MRR, độ trễ, chi phí trên ít nhất 200 câu.
- **Phải có:** quy trình viết câu hỏi rõ ràng, giấy phép của tài liệu nguồn, và người thứ hai kiểm tra một phần nhãn.

## E. Đọc hóa đơn có người duyệt

Trích thông tin từ ảnh hóa đơn thành dữ liệu có cấu trúc. Trường nào không chắc thì chuyển cho người.

- **Vì sao đáng làm:** tin tuyển AI Engineer của KiotViet nêu cụ thể việc đọc hóa đơn và đơn hàng từ ảnh chụp.
- **Số đo:** độ chính xác từng trường, tỷ lệ phải nhờ người, chi phí mỗi hóa đơn.
- **Phải có:** dữ liệu công khai hoặc hóa đơn giả lập. Không dùng hóa đơn thật của người khác.

## Chưa nên làm

- Chatbot PDF chung chung không có eval.
- Hệ thống nhiều agent khi một agent chưa đo được.
- Tự train LLM từ đầu.

## Căn cứ

Đọc ngày 26/12/2026, cả hai tin đã đóng nhưng cho thấy nhà tuyển dụng cần gì. Đây là hai tin, không phải khảo sát thị trường, nên hãy đối chiếu với tin đang mở trước khi chọn.

- [LLMOps Engineer, Viettel Cyber Security](https://glints.com/vn/opportunities/jobs/llmops-engineer/5d8ace14-a68e-474c-8f54-d4cd951c177a): 1 đến 3 năm kinh nghiệm.
- [AI Engineer, KiotViet](https://about.kiotviet.vn/jobs/ai-engineer-4/): 3 đến 5 năm kinh nghiệm. Yêu cầu RAG, agent, đánh giá chất lượng, model registry, giám sát.
