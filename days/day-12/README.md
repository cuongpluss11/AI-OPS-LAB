# Ngày 12: Bảo mật và red team

Phần 3: LLMOps · Tick tiến độ ở [issue #12](https://github.com/cuongpluss11/AI-OPS-LAB/issues/12)

**Mục tiêu:** Tìm ra lỗ hổng trước khi người khác tìm ra.

## Lý thuyết

Đọc [lý thuyết](1-theory.md), khoảng 1 giờ. Đóng bài lại, tự trả lời phần **Tự kiểm tra** ở cuối.

## Trắc nghiệm và thực hành trên web

Làm thẳng trên trình duyệt, không cần cài gì. Phần này cần đăng nhập, riêng [AIOps Peach](https://aiops.devopsforpeach.dev/) còn phải gửi yêu cầu và chờ duyệt. Chưa được duyệt thì vẫn mở được cột Đọc.

| Bài | Nội dung | Đọc | Làm |
|---|---|---|---|
| Bảo mật hệ thống AI và agent | Các kiểu tấn công vào LLM | [Bài đọc](https://devopsforpeach.dev/learn/security/ai-security/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#security-ai-security) |
| Guardrail | OWASP LLM Top 10, phòng thủ nhiều lớp | [Bài đọc](https://aiops.devopsforpeach.dev/learn/llmops/ai-safety-guardrails/) | [Trắc nghiệm, thực hành](https://aiops.devopsforpeach.dev/#llmops-ai-safety-guardrails) |
| Bảo mật ứng dụng và API | Threat model, injection, XSS | [Bài đọc](https://devopsforpeach.dev/learn/security/appsec-api/) | [Trắc nghiệm, thực hành](https://devopsforpeach.dev/#security-appsec-api) |

**Sửa máy hỏng:** mỗi bài là một máy Linux chạy ngay trong trình duyệt.

- [rotate-it](https://devopsforpeach.dev/challenges/rotate-it/): Đổi API key bị lộ mà không làm hỏng dịch vụ.
- [open-door](https://devopsforpeach.dev/challenges/open-door/): Đóng ba đường leo lên quyền root.
- [uninvited-guest](https://devopsforpeach.dev/challenges/uninvited-guest/): Lần theo log một vụ xâm nhập.

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- Trả lời được bằng lời của mình: *Vì sao guardrail thôi là chưa đủ để chặn injection gián tiếp?*

## Làm trên repo, không bắt buộc

Phần này chạy trên máy bạn. Để dành tới khi project cần. Cách làm từng bước: [thực hành](2-practice.md).

<details>
<summary>Danh sách việc</summary>

**Phần lõi**

- Viết threat model theo template.
- Kiểm tra đầu vào, đầu ra và schema của output.
- Viết 10 câu tấn công vào chính hệ thống của bạn, đưa vào test.

**Phá và đo**

- **Phá:** Chèn một câu lệnh độc hại vào một file trong `data/kb`. Hệ thống không được làm theo.
- **Đo**, ghi vào `docs/metrics.md`: Tỷ lệ tấn công thành công trước và sau, tỷ lệ chặn nhầm.

**Mở rộng**

- Chạy red team tự động bằng promptfoo.
- Đo tỷ lệ chặn nhầm câu hỏi hợp lệ.

</details>

## Tra cứu thêm

- [OWASP Top 10 cho LLM, bản 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/)
- [promptfoo: red team](https://www.promptfoo.dev/docs/red-team/)

---

[← Ngày 11](../day-11/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 13 →](../day-13/README.md)
