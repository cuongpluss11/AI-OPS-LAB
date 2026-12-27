# Ngày 13: Agent, MCP, quyền dùng tool

Phần 3: LLMOps · Tick tiến độ ở [issue #13](https://github.com/cuongpluss11/AI-OPS-LAB/issues/13)

**Mục tiêu:** Agent làm được việc nhưng không vượt quyền.

## Lý thuyết

Đọc [lý thuyết](1-theory.md), khoảng 1 giờ. Đóng bài lại, tự trả lời phần **Tự kiểm tra** ở cuối.

## Trắc nghiệm và thực hành trên web

Làm thẳng trên trình duyệt, không cần cài gì. Phần này cần đăng nhập, riêng [AIOps Peach](https://aiops.devopsforpeach.dev/) còn phải gửi yêu cầu và chờ duyệt. Chưa được duyệt thì vẫn mở được cột Đọc.

| Bài | Nội dung | Đọc | Làm |
|---|---|---|---|
| Tool calling | Tool, xử lý lỗi, bảo mật tool | [Bài đọc](https://aiops.devopsforpeach.dev/learn/agents/tool-calling/) | [Trắc nghiệm, thực hành](https://aiops.devopsforpeach.dev/#agents-tool-calling) |
| Người duyệt | Dừng lại hỏi người, lưu trạng thái | [Bài đọc](https://aiops.devopsforpeach.dev/learn/agents/human-in-the-loop/) | [Trắc nghiệm, thực hành](https://aiops.devopsforpeach.dev/#agents-human-in-the-loop) |
| MCP | Kiến trúc, viết server, bảo mật | [Bài đọc](https://aiops.devopsforpeach.dev/learn/agents/model-context-protocol/) | [Trắc nghiệm, thực hành](https://aiops.devopsforpeach.dev/#agents-model-context-protocol) |

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- Trả lời được bằng lời của mình: *Excessive agency là gì? Bạn chặn nó ở lớp nào?*

## Làm trên repo, không bắt buộc

Phần này chạy trên máy bạn. Để dành tới khi project cần. Cách làm từng bước: [thực hành](2-practice.md).

<details>
<summary>Danh sách việc</summary>

**Phần lõi**

- Tự viết vòng lặp agent với 3 tool: tìm tài liệu, tra đơn hàng giả lập, tạo ticket.
- Kiểm tra quyền trong code của tool. Tạo ticket phải có người duyệt.
- Giới hạn số bước và chi phí mỗi việc.

**Phá và đo**

- **Phá:** Yêu cầu agent tra đơn hàng của người khác, rồi cho nó một việc không thể hoàn thành.
- **Đo**, ghi vào `docs/metrics.md`: Tỷ lệ hoàn thành trên 10 việc, số bước và chi phí mỗi việc.

**Mở rộng**

- Chấm cả chuỗi bước trên 10 việc, không chỉ câu trả lời cuối.
- Đưa các tool ra thành một MCP server.

</details>

## Tra cứu thêm

- [LLM Zoomcamp 1, phần 2: function calling và agent loop](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/01-agentic-rag)
- [MCP docs](https://modelcontextprotocol.io/)

---

[← Ngày 12](../day-12/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 14 →](../day-14/README.md)
