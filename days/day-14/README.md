# Ngày 14: Release LLM, fine-tune, vLLM

Phần 3: LLMOps · Tick tiến độ ở [issue #14](https://github.com/cuongpluss11/AI-OPS-LAB/issues/14)

**Mục tiêu:** Đổi prompt hay model cũng an toàn như đổi code.

## Lý thuyết

Đọc [lý thuyết](1-theory.md), khoảng 1 giờ. Đóng bài lại, tự trả lời phần **Tự kiểm tra** ở cuối.

## Trắc nghiệm và thực hành trên web

Làm thẳng trên trình duyệt, không cần cài gì. Phần này cần đăng nhập, riêng [AIOps Peach](https://aiops.devopsforpeach.dev/) còn phải gửi yêu cầu và chờ duyệt. Chưa được duyệt thì vẫn mở được cột Đọc.

| Bài | Nội dung | Đọc | Làm |
|---|---|---|---|
| Chấm offline và online | Đọc lại bài so sánh hai kiểu chấm | [Bài đọc](https://aiops.devopsforpeach.dev/learn/llmops/evaluation-metrics/) | [Trắc nghiệm, thực hành](https://aiops.devopsforpeach.dev/#llmops-evaluation-metrics) |
| So sánh thí nghiệm | So các phiên bản RAG với nhau | [Bài đọc](https://aiops.devopsforpeach.dev/learn/llmops/experiment-comparison/) | [Trắc nghiệm, thực hành](https://aiops.devopsforpeach.dev/#llmops-experiment-comparison) |
| RAG hay fine-tune | Đọc lại bài so sánh ba cách | [Bài đọc](https://aiops.devopsforpeach.dev/learn/ai-foundations/rag-theory/) | [Trắc nghiệm, thực hành](https://aiops.devopsforpeach.dev/#ai-foundations-rag-theory) |

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- Trả lời được bằng lời của mình: *Eval chập chờn vì model không tất định. Bạn xử lý thế nào?*

## Làm trên repo, không bắt buộc

Phần này chạy trên máy bạn. Để dành tới khi project cần. Cách làm từng bước: [thực hành](2-practice.md).

<details>
<summary>Danh sách việc</summary>

**Phần lõi**

- Chạy eval câu trả lời trong CI khi prompt, model hoặc tài liệu thay đổi.
- Đổi và quay lại phiên bản prompt bằng cấu hình.
- Viết decision memo: prompt, RAG hay fine-tune cho việc phân loại ý định.

**Phá và đo**

- **Phá:** Mở PR với một prompt tệ hơn. CI phải chặn.
- **Đo**, ghi vào `docs/metrics.md`: Thời gian và chi phí mỗi lần eval trong CI, bảng so sánh các lựa chọn.

**Mở rộng**

- Canary prompt mới cho 10% request.
- Chạy LoRA trên model nhỏ bằng GPU của Colab hoặc thuê theo giờ.
- Đo vLLM: thời gian tới token đầu tiên và thông lượng. Tắt GPU ngay sau khi đo.

</details>

## Tra cứu thêm

- [promptfoo: CI/CD](https://www.promptfoo.dev/docs/integrations/ci-cd/)
- [Hugging Face PEFT docs](https://huggingface.co/docs/peft)
- [vLLM docs](https://docs.vllm.ai/)

---

[← Ngày 13](../day-13/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 15 →](../day-15/README.md)
