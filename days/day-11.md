# Ngày 11: Gateway, độ tin cậy, chi phí

Phần 3: LLMOps

**Mục tiêu:** Provider sập thì người dùng vẫn được trả lời.

## Học (tối đa 1 giờ)

Đọc nguồn đầu tiên, các nguồn còn lại để tra cứu.

- [LiteLLM docs](https://docs.litellm.ai/)
- [DevOps Peach: Resilience và chaos](https://devopsforpeach.dev/#sre-resilience-chaos)
- [DevOps Peach: Chi phí AI](https://devopsforpeach.dev/#finops-ai-cost)

## Thực hành: phần lõi

- [ ] Gọi model qua LiteLLM: timeout, retry, model dự phòng.
- [ ] Đặt giới hạn token, số request và ngân sách.
- [ ] Viết cost model theo template.

## Thực hành: phần mở rộng

- [ ] Cache câu hỏi trùng, có thời hạn.
- [ ] Chuyển câu dễ sang model nhỏ và đo chất lượng.

## Phá, đo, giải thích

- [ ] **Phá:** Chặn provider chính khi đang có tải. Đo xem người dùng thấy gì.
- [ ] **Đo**, ghi vào `docs/metrics.md`: Chi phí mỗi 1.000 request, tỷ lệ cache trúng.
- [ ] **Giải thích** trong `notes/day-11.md`: Retry có thể làm sự cố nặng hơn như thế nào?

---

[← Ngày 10](day-10.md) · [Roadmap](../ROADMAP.md) · [Ngày 12 →](day-12.md)
