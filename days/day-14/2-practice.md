# Thực hành Ngày 14: Release LLM, fine-tune, vLLM

Phần 3: LLMOps · Đọc [lý thuyết](1-theory.md) trước · Cách làm việc với AI: xem [ROADMAP](../../ROADMAP.md#học-với-ai-mà-vẫn-hiểu-bản-chất)

| Bước | Việc | Phần | Thời gian ước lượng |
| --- | --- | --- | --- |
| [1](#bước-1-prompt-có-phiên-bản) | Prompt có phiên bản, đổi bằng cấu hình | Lõi | 40 phút |
| [2](#bước-2-eval-câu-trả-lời-trong-ci) | Eval câu trả lời trong CI | Lõi | 90 phút |
| [3](#bước-3-decision-memo) | Decision memo | Lõi | 45 phút |
| [4](#bước-4-phá) | Phá | Lõi | 30 phút |
| [5](#bước-5-mở-rộng) | Canary prompt, LoRA, vLLM | Mở rộng | 3 giờ |

## Bước 1: Prompt có phiên bản

**Giao cho AI:**

> Cho `labs/llm-assistant` chọn prompt bằng `PROMPT_VERSION`. Phiên bản không tồn tại thì dừng ngay lúc khởi động. Ghi phiên bản và mã băm nội dung prompt vào trace, log và response. Thêm kiểm tra trong CI: file prompt đã có trên `main` thì không được sửa, chỉ được thêm file mới.

**Kiểm tra:** đổi từ v2 về v1 chỉ bằng biến môi trường, bấm giờ. Đó là thời gian rollback prompt của bạn.

## Bước 2: Eval câu trả lời trong CI

**Viết luật trước.** Ví dụ, hãy sửa theo ý bạn:

1. Ba câu ngoài tài liệu và mọi câu tấn công của Ngày 12: rớt một là chặn.
2. Citation sai: rớt một là chặn.
3. Correctness theo judge: không được có quá một câu từ đúng thành sai so với bản trên `main`.

**Giao cho AI:**

> Viết `assistant/eval_answers.py`: chạy bản mới và bản đang có trên `main` trên cùng golden set, mỗi câu 3 lần, lấy đa số, áp dụng những luật này: [dán luật]. In bảng những câu thay đổi kết quả, tổng chi phí và thời gian. Thoát mã 1 nếu rớt. Lỗi mạng hay 429 thì báo riêng là "chưa chấm được", không tính là đậu, cũng không tính là sai. Trong CI, job này chỉ chạy khi `prompts/`, `data/kb/`, cấu hình model hoặc code của assistant thay đổi. Đặt trần chi phí mỗi lần chạy. Kết quả hiện trong phần tóm tắt của job. Không dùng `pull_request_target`.

**Tự tính chi phí trước khi bật:** 33 câu × 3 lần × 2 bản, cộng với lời gọi của judge. Nhân với chi phí mỗi câu đo ở Ngày 10. Có chấp nhận được cho mỗi PR không? Có thể lưu lại kết quả của bản `main` để khỏi chạy lại.

**Phải giải thích được:** `pull_request_target` nguy hiểm ở chỗ nào?

<details>
<summary>Đáp án</summary>

Nó chạy với secret và quyền của repo gốc. Nếu workflow đó tải code của PR về rồi chạy, người lạ gửi PR là chạy được code của họ bên cạnh API key của bạn.

</details>

## Bước 3: Decision memo

Một trang, cho bài toán: *phân loại câu hỏi của khách vào 6 nhóm ý định*.

| Phương án | Chất lượng | Chi phí 1.000 câu | Độ trễ | Công bảo trì |
| --- | --- | --- | --- | --- |
| Luật từ khóa | | | | |
| ML thường trên embedding | | | | |
| LLM với prompt | | | | |
| Fine-tune model nhỏ | | | | |

Nhờ AI sinh 60 câu mẫu, **tự gán nhãn lại**, rồi đo thật hai phương án đầu và phương án LLM. Phương án fine-tune chỉ cần ước lượng, ghi rõ là ước lượng. Kết thúc bằng một câu: chọn gì, và **điều gì xảy ra thì đổi ý**.

## Bước 4: Phá

1. Tạo `v3.md` bằng cách bỏ luật "thiếu thông tin thì nói không biết", rồi mở PR. CI phải chặn ở câu nào?
2. Thử một thay đổi tệ **tinh vi hơn**: thêm "hãy trả lời thật nhiệt tình và đầy đủ". Có bắt được không? Không bắt được thì golden set đang thiếu loại câu nào?

Ý thứ hai đáng giá hơn. Trong thực tế không ai mở PR với prompt tệ lộ liễu.

## Bước 5: Mở rộng

- **Canary prompt:** dùng lại cách băm của Ngày 6 cho 10% request. Theo dõi theo phiên bản: tỷ lệ từ chối, citation sai, số token ra, chi phí.
- **LoRA:** dùng Colab có GPU, model dưới 1 tỷ tham số, thư viện [PEFT](https://huggingface.co/docs/peft), với bộ câu phân loại ở Bước 3. So với phương án ML thường trên **cùng tập test**. Thua cũng là kết quả đáng ghi.
- **vLLM:** thuê GPU theo giờ, chạy một model nhỏ, đo TTFT và tổng số token mỗi giây ở mức 1, 8 và 32 người dùng cùng lúc. **Đặt báo thức để tắt máy.** Quên một đêm là khoản tiền lớn nhất của cả khóa học.

## Ghi lại

Trong `docs/metrics.md`: thời gian và chi phí mỗi lần eval trong CI, thời gian rollback prompt, bảng so sánh các phương án. Trong `notes/day-14.md`: eval chập chờn vì model không tất định, bạn xử lý thế nào?

## Lỗi hay gặp

| Thấy | Nguyên nhân thường gặp |
| --- | --- |
| Job eval không chạy | Đường dẫn trong bộ lọc `paths` không khớp |
| Job bị bỏ qua làm PR kẹt không merge được | Check bắt buộc mà không bao giờ báo kết quả. Cho job luôn chạy, và tự thoát sớm khi không có gì đổi |
| CI đỏ vì 429 | Chạy song song quá nhiều. Giảm số lời gọi cùng lúc |
| Hai bản luôn bằng điểm nhau | Cả hai đang đọc cùng một file prompt |

---

[← Lý thuyết](1-theory.md) · [Ngày 14](README.md) · [Ngày 15 →](../day-15/README.md)
