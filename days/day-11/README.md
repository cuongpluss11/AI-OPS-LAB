# Ngày 11: Gateway, độ tin cậy, chi phí

Phần 3: LLMOps · Tick tiến độ ở [issue #11](https://github.com/cuongpluss11/AI-OPS-LAB/issues/11)

**Mục tiêu:** Provider sập thì người dùng vẫn được trả lời.

## Đọc và làm theo thứ tự

| | File | Nội dung |
|---|---|---|
| 1 | [Lý thuyết](1-theory.md) | Hiểu bản chất, tính tay ví dụ, tự kiểm tra |
| 2 | [Thực hành](2-practice.md) | Từng bước: yêu cầu giao cho AI, cách kiểm tra, điều phải giải thích được |

## Phần lõi

- Gọi model qua LiteLLM: timeout, retry, model dự phòng.
- Đặt giới hạn token, số request và ngân sách.
- Viết cost model theo template.

## Phá, đo, giải thích

- **Phá:** Chặn provider chính khi đang có tải. Đo xem người dùng thấy gì.
- **Đo**, ghi vào `docs/metrics.md`: Chi phí mỗi 1.000 request, tỷ lệ cache trúng.
- **Giải thích** trong `notes/day-11.md`: Retry có thể làm sự cố nặng hơn như thế nào?

## Phần mở rộng

- Cache câu hỏi trùng, có thời hạn.
- Chuyển câu dễ sang model nhỏ và đo chất lượng.

## Tra cứu thêm

- [LiteLLM docs](https://docs.litellm.ai/)
- [DevOps Peach: Resilience và chaos](https://devopsforpeach.dev/#sre-resilience-chaos)
- [DevOps Peach: Chi phí AI](https://devopsforpeach.dev/#finops-ai-cost)

---

[← Ngày 10](../day-10/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 12 →](../day-12/README.md)
