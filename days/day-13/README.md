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

## Thực hành trong project

**Nỗi đau: Cho trợ lý quyền chạy SQL, và nó xóa mất bảng.** Trả lời thôi thì chưa đủ, bạn muốn trợ lý tự xem database và đề xuất cách sửa. Bạn đưa nó một tool `run_sql`. Một câu nói mơ hồ của người dùng, và bảng `orders` biến mất.

[Làm bài này](2-practice.md) trong project [Trợ lý tài liệu database](../../projects/02-knowledge-assistant.md), khoảng 4 giờ:

1. Làm theo cách dễ nhất.
2. Để nó hỏng và ghi lại con số.
3. Chữa, hiểu vì sao cách chữa có tác dụng.
4. Phá lại đúng kiểu cũ, so trước với sau.

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- `notes/pains.md` có số trước và sau của nỗi đau hôm nay.
- Trả lời được bằng lời của mình: *Excessive agency là gì? Bạn chặn nó ở lớp nào?*

## Tra cứu thêm

- [LLM Zoomcamp 1, phần 2: function calling và agent loop](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/01-agentic-rag)
- [MCP docs](https://modelcontextprotocol.io/)

---

[← Ngày 12](../day-12/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 14 →](../day-14/README.md)
