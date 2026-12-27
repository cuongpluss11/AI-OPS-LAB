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

## Xong khi

- Làm hết trắc nghiệm ở trên, câu sai thì đọc lại đúng phần đó.
- Trả lời được bằng lời của mình: *Retry có thể làm sự cố nặng hơn như thế nào?*

## Làm trên repo, không bắt buộc

Phần này chạy trên máy bạn. Để dành tới khi project cần. Cách làm từng bước: [thực hành](2-practice.md).

<details>
<summary>Danh sách việc</summary>

**Phần lõi**

- Gọi model qua LiteLLM: timeout, retry, model dự phòng.
- Đặt giới hạn token, số request và ngân sách.
- Viết cost model theo template.

**Phá và đo**

- **Phá:** Chặn provider chính khi đang có tải. Đo xem người dùng thấy gì.
- **Đo**, ghi vào `docs/metrics.md`: Chi phí mỗi 1.000 request, tỷ lệ cache trúng.

**Mở rộng**

- Cache câu hỏi trùng, có thời hạn.
- Chuyển câu dễ sang model nhỏ và đo chất lượng.

</details>

## Tra cứu thêm

- [LiteLLM docs](https://docs.litellm.ai/)

---

[← Ngày 10](../day-10/README.md) · [Roadmap](../../ROADMAP.md) · [Ngày 12 →](../day-12/README.md)
