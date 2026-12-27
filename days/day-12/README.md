# Ngày 12: Bảo mật và red team

Phần 3: LLMOps · Tick tiến độ ở [issue #12](https://github.com/cuongpluss11/AI-OPS-LAB/issues/12)

**Mục tiêu:** Tìm ra lỗ hổng trước khi người khác tìm ra.

## Đọc và làm theo thứ tự

| | File | Nội dung |
|---|---|---|
| 1 | [Lý thuyết](1-theory.md) | Hiểu bản chất, tính tay ví dụ, tự kiểm tra |
| 2 | [Thực hành](2-practice.md) | Từng bước: yêu cầu giao cho AI, cách kiểm tra, điều phải giải thích được |

## Phần lõi

- Viết threat model theo template.
- Kiểm tra đầu vào, đầu ra và schema của output.
- Viết 10 câu tấn công vào chính hệ thống của bạn, đưa vào test.

## Phá, đo, giải thích

- **Phá:** Chèn một câu lệnh độc hại vào một file trong `data/kb`. Hệ thống không được làm theo.
- **Đo**, ghi vào `docs/metrics.md`: Tỷ lệ tấn công thành công trước và sau, tỷ lệ chặn nhầm.
- **Giải thích** trong `notes/day-12.md`: Vì sao guardrail thôi là chưa đủ để chặn injection gián tiếp?

## Phần mở rộng

- Chạy red team tự động bằng promptfoo.
- Đo tỷ lệ chặn nhầm câu hỏi hợp lệ.

## Tra cứu thêm

- [OWASP Top 10 cho LLM, bản 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/)
- [promptfoo: red team](https://www.promptfoo.dev/docs/red-team/)
- [DevOps Peach: Bảo mật AI](https://devopsforpeach.dev/#security-ai-security)

---

[← Ngày 11](../day-11/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 13 →](../day-13/README.md)
