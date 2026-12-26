# Project 3: Support Copilot

Capstone ghép hai project trước: phân loại ticket, trả lời câu hỏi chính sách, tra đơn hàng và chuyển ca khó cho người.

```mermaid
flowchart LR
    T[Ticket] --> C[Phân loại ý định, mức ưu tiên]
    C -->|Hỏi chính sách| R[RAG]
    C -->|Đơn hàng| A[Agent và tool]
    C -->|Khó hoặc rủi ro| H[Người xử lý]
    R --> G[Guardrail]
    A --> G
    G --> O[Trả lời]
    G -->|Không chắc| H
```

## Yêu cầu

- [ ] Bộ phân loại lấy từ pipeline của project 1, RAG lấy từ project 2.
- [ ] Agent có bảng quyền. Hành động có rủi ro phải có người duyệt.
- [ ] Eval bốn lớp: phân loại, retrieval, câu trả lời, chuỗi bước của agent.
- [ ] Một ticket để lại một trace xuyên suốt.
- [ ] Cost model theo ticket và alert ngân sách.
- [ ] PRR đã điền, chỗ chưa đạt có lý do.

## Nghiệm thu

1. Game day: 5 sự cố trong `labs/drills.md`, chỉ dùng runbook và dashboard.
2. Load test gấp 10 lần tải bình thường, có số trước và sau khi tối ưu.
3. Người khác deploy, chạy eval và rollback chỉ bằng tài liệu.
4. Rubric từ 12/16.

## Mẫu dòng CV

> Xây hệ thống hỗ trợ khách hàng kết hợp phân loại ML, RAG và agent có người duyệt. Tự xử lý [x]% trong [n] ticket thử nghiệm, chi phí [y] USD mỗi ticket, vượt qua 5 bài diễn tập sự cố.
