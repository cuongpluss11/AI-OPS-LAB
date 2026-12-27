# Ngày 11: Gateway, độ tin cậy, chi phí

Phần 3: LLMOps · Tick tiến độ ở [issue #11](https://github.com/cuongpluss11/AI-OPS-LAB/issues/11)

**Mục tiêu:** Provider sập thì người dùng vẫn được trả lời.

## Lý thuyết

Đọc [lý thuyết](1-theory.md), khoảng 1 giờ. Đóng bài lại, tự trả lời phần **Tự kiểm tra** ở cuối.

## Trắc nghiệm và thực hành trên web

Làm thẳng trên trình duyệt, không cần cài gì. Phần này cần đăng nhập.

| Bài | Nội dung | Đọc | Làm |
|---|---|---|---|
| Thiết kế hệ thống LLM | Gateway, cache, chi phí | [Bài đọc](https://devopsforpeach.dev/learn/system-design/llm-systems/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#system-design-llm-systems) |
| Resilience và chaos | Chịu lỗi khi dịch vụ khác hỏng | [Bài đọc](https://devopsforpeach.dev/learn/sre/resilience-chaos/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#sre-resilience-chaos) |
| Chi phí AI | Tính và giới hạn tiền dùng LLM | [Bài đọc](https://devopsforpeach.dev/learn/finops/ai-cost/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#finops-ai-cost) |

**Sửa máy hỏng:** mỗi bài là một máy Linux chạy ngay trong trình duyệt.

- [poisoned-mirror](https://devopsforpeach.dev/challenges/poisoned-mirror/): Kiểm tra file tải về, chuyển nguồn dự phòng, hỏng thì chặn.

## Thực hành trong project

**Nỗi đau: Nhà cung cấp LLM treo và kéo sập cả hệ thống.** Nhà cung cấp LLM không chết, họ chỉ chậm. Vài phút sau, cả những trang không dùng LLM của bạn cũng đứng. Cùng tuần đó, một vòng lặp lỗi đốt hết tiền API trong một đêm.

[Làm bài này](2-practice.md) trong project [Trợ lý tài liệu database](../../projects/02-knowledge-assistant.md), khoảng 3 đến 4 giờ:

1. Làm theo cách dễ nhất.
2. Để nó hỏng và ghi lại con số.
3. Chữa, hiểu vì sao cách chữa có tác dụng.
4. Phá lại đúng kiểu cũ, so trước với sau.

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- `notes/pains.md` có số trước và sau của nỗi đau hôm nay.
- Trả lời được bằng lời của mình: *Retry có thể làm sự cố nặng hơn như thế nào?*

## Tra cứu thêm

- [LiteLLM docs](https://docs.litellm.ai/)

---

[← Ngày 10](../day-10/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 12 →](../day-12/README.md)
