# Ngày 13: Agent, MCP, quyền dùng tool

Phần 3: LLMOps · Tick tiến độ ở [issue #13](https://github.com/cuongpluss11/AI-OPS-LAB/issues/13)

**Mục tiêu:** Agent làm được việc nhưng không vượt quyền.

## Đọc và làm theo thứ tự

| | File | Nội dung |
|---|---|---|
| 1 | [Lý thuyết](1-theory.md) | Hiểu bản chất, tính tay ví dụ, tự kiểm tra |
| 2 | [Thực hành](2-practice.md) | Từng bước: yêu cầu giao cho AI, cách kiểm tra, điều phải giải thích được |

## Phần lõi

- Tự viết vòng lặp agent với 3 tool: tìm tài liệu, tra đơn hàng giả lập, tạo ticket.
- Kiểm tra quyền trong code của tool. Tạo ticket phải có người duyệt.
- Giới hạn số bước và chi phí mỗi việc.

## Phá, đo, giải thích

- **Phá:** Yêu cầu agent tra đơn hàng của người khác, rồi cho nó một việc không thể hoàn thành.
- **Đo**, ghi vào `docs/metrics.md`: Tỷ lệ hoàn thành trên 10 việc, số bước và chi phí mỗi việc.
- **Giải thích** trong `notes/day-13.md`: Excessive agency là gì? Bạn chặn nó ở lớp nào?

## Phần mở rộng

- Chấm cả chuỗi bước trên 10 việc, không chỉ câu trả lời cuối.
- Đưa các tool ra thành một MCP server.

## Tra cứu thêm

- [LLM Zoomcamp 1, phần 2: function calling và agent loop](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/01-agentic-rag)
- [MCP docs](https://modelcontextprotocol.io/)
- [AIOps Peach: Human in the loop](https://aiops.devopsforpeach.dev/#agents-human-in-the-loop)

---

[← Ngày 12](../day-12/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 14 →](../day-14/README.md)
