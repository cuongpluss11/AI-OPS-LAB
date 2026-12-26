# Ngày 14: Release LLM, fine-tune, vLLM

Phần 3: LLMOps

**Mục tiêu:** Đổi prompt hay model cũng an toàn như đổi code.

## Học (tối đa 1 giờ)

Đọc nguồn đầu tiên, các nguồn còn lại để tra cứu.

- [promptfoo: CI/CD](https://www.promptfoo.dev/docs/integrations/ci-cd/)
- [Hugging Face PEFT docs](https://huggingface.co/docs/peft)
- [vLLM docs](https://docs.vllm.ai/)

## Thực hành: phần lõi

- [ ] Chạy eval câu trả lời trong CI khi prompt, model hoặc tài liệu thay đổi.
- [ ] Đổi và quay lại phiên bản prompt bằng cấu hình.
- [ ] Viết decision memo: prompt, RAG hay fine-tune cho việc phân loại ý định.

## Thực hành: phần mở rộng

- [ ] Canary prompt mới cho 10% request.
- [ ] Chạy LoRA trên model nhỏ bằng GPU của Colab hoặc thuê theo giờ.
- [ ] Đo vLLM: thời gian tới token đầu tiên và thông lượng. Tắt GPU ngay sau khi đo.

## Phá, đo, giải thích

- [ ] **Phá:** Mở PR với một prompt tệ hơn. CI phải chặn.
- [ ] **Đo**, ghi vào `docs/metrics.md`: Thời gian và chi phí mỗi lần eval trong CI, bảng so sánh các lựa chọn.
- [ ] **Giải thích** trong `notes/day-14.md`: Eval chập chờn vì model không tất định. Bạn xử lý thế nào?

---

[← Ngày 13](day-13.md) · [Roadmap](../ROADMAP.md) · [Ngày 15 →](day-15.md)
