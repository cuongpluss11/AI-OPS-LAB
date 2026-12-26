# Ngày 12: Bảo mật và red team

Phần 3: LLMOps

**Mục tiêu:** Tìm ra lỗ hổng trước khi người khác tìm ra.

## Học (tối đa 1 giờ)

Đọc nguồn đầu tiên, các nguồn còn lại để tra cứu.

- [OWASP Top 10 cho LLM, bản 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/)
- [promptfoo: red team](https://www.promptfoo.dev/docs/red-team/)
- [DevOps Peach: Bảo mật AI](https://devopsforpeach.dev/#security-ai-security)

## Thực hành: phần lõi

- [ ] Viết threat model theo template.
- [ ] Kiểm tra đầu vào, đầu ra và schema của output.
- [ ] Viết 10 câu tấn công vào chính hệ thống của bạn, đưa vào test.

## Thực hành: phần mở rộng

- [ ] Chạy red team tự động bằng promptfoo.
- [ ] Đo tỷ lệ chặn nhầm câu hỏi hợp lệ.

## Phá, đo, giải thích

- [ ] **Phá:** Chèn một câu lệnh độc hại vào một file trong `data/kb`. Hệ thống không được làm theo.
- [ ] **Đo**, ghi vào `docs/metrics.md`: Tỷ lệ tấn công thành công trước và sau, tỷ lệ chặn nhầm.
- [ ] **Giải thích** trong `notes/day-12.md`: Vì sao guardrail thôi là chưa đủ để chặn injection gián tiếp?

---

[← Ngày 11](day-11.md) · [Roadmap](../ROADMAP.md) · [Ngày 13 →](day-13.md)
