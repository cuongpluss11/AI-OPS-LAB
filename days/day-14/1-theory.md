# Lý thuyết Ngày 14: Release LLM, fine-tune, vLLM

Phần 3: LLMOps · Đọc xong thì làm [trắc nghiệm trên web](README.md#trắc-nghiệm-và-thực-hành-trên-web) · Khoảng 1 giờ, theo ước lượng

Hôm nay xoay quanh một câu hỏi: **đổi một câu trong prompt có thể làm hỏng 10% câu trả lời mà không test nào đỏ. Làm sao đổi mà vẫn yên tâm?** Câu trả lời ghép từ những thứ bạn đã có: golden set, gate, canary và rollback.

## 1. Một bản release của ứng dụng LLM gồm gì

```text
code + prompt + model + tham số + chỉ mục tài liệu
```

Đổi bất kỳ thứ nào cũng là một bản mới và phải qua eval. Có những thay đổi **bạn không hề làm**: nhà cung cấp cập nhật model dưới cùng một cái tên. Vì vậy hãy ghim phiên bản model cụ thể nếu nhà cung cấp cho phép, và chạy eval định kỳ kể cả khi không ai đổi gì.

## 2. Eval trong CI

| Tầng | Chạy khi | Tốn | Bắt được |
| --- | --- | --- | --- |
| Test thường, LLM giả | Mọi PR | Không | Code hỏng, sai schema |
| Eval retrieval | Mọi PR | Không, nếu dùng BM25 | Tài liệu, cách cắt đoạn tệ đi |
| Eval câu trả lời, LLM thật | Khi prompt, model hoặc tài liệu đổi | Có | Câu trả lời tệ đi |

Tầng ba cần API key trong CI. Lưu ý bảo mật: PR từ người lạ **không được** chạy với key của bạn, vì họ có thể sửa code để in key ra. GitHub mặc định không đưa secret cho PR từ fork, đừng tìm cách mở ra.

### Đậu hay rớt

Đừng chỉ so với một con số cố định. Hãy **so với bản đang chạy**, chạy cùng lúc, trên cùng bộ câu hỏi:

- Có câu nào trước đúng nay sai không?
- Câu loại **không được phép sai**, như từ chối, bảo mật, số tiền, có rớt câu nào không? Rớt một là chặn.
- Phần còn lại: tỷ lệ đạt không giảm quá mức cho phép.

## 3. Eval chập chờn

Cùng câu hỏi, hai lần chạy có thể ra hai câu khác nhau. Đặt temperature bằng 0 làm bớt dao động nhưng không bảo đảm giống hệt, và một số model không cho chỉnh.

Cách xử lý, theo thứ tự:

1. **Tách phần tất định ra.** Schema, citation, từ cấm đều kiểm tra bằng code.
2. **Chạy lặp.** Mỗi câu 3 lần, lấy đa số. Một câu lúc đúng lúc sai cũng là thông tin: nó đang ở ranh giới.
3. **Chừa biên.** Với 30 câu, một câu là 3,3 điểm phần trăm. Đặt ngưỡng chặn ở mức giảm 1% là đặt trên nhiễu.
4. **Thêm câu hỏi.** Bộ đề lớn hơn thì con số ổn định hơn.

Điều không được làm: **bấm chạy lại tới khi xanh**. Lúc đó gate chỉ còn là trò may rủi.

## 4. Prompt có phiên bản, đổi bằng cấu hình

Mỗi phiên bản là một file: `prompts/answer/v1.md`, `v2.md`. File đã dùng thì **không sửa nữa**, chỉ thêm file mới. Biến `PROMPT_VERSION` chọn file. Rollback là đổi biến, giống dời alias ở Ngày 4.

Mọi trace ghi phiên bản prompt. Không có nó thì khi chất lượng tụt, bạn không biết do ai.

**Canary cho prompt** giống Ngày 6: 10% người dùng nhận bản mới. Khác ở chỗ "hỏng" khó đo hơn, vì không có mã 500. Bạn theo dõi: tỷ lệ từ chối, tỷ lệ citation sai, độ dài, chi phí, tỷ lệ bấm không thích.

## 5. Prompt, RAG hay fine-tune

| Vấn đề | Công cụ đúng |
| --- | --- |
| Model không làm theo định dạng | Prompt, structured output |
| Model **thiếu kiến thức** của bạn | RAG |
| Kiến thức thay đổi hằng tuần | RAG |
| Cần **phong cách** hoặc một kỹ năng hẹp, thật ổn định | Fine-tune |
| Prompt dài hàng nghìn token, gọi rất nhiều lần | Fine-tune model nhỏ để giảm chi phí |

Câu dễ nhớ: **RAG đưa sách cho model đọc, fine-tune rèn thói quen cho nó.** Fine-tune để nhồi kiến thức là lỗi phổ biến nhất: tốn công, khó cập nhật, và nó vẫn bịa.

Với việc phân loại ý định của khách, đừng quên phương án thứ tư: một model ML thường, như hồi quy logistic trên embedding. Rẻ, nhanh, và có khi là đủ. Baseline luôn đi trước.

### LoRA

Fine-tune toàn bộ là chỉnh hàng tỷ con số. **LoRA** giữ nguyên model gốc và chỉ học một phần bổ sung nhỏ. Một ma trận 1.000 × 1.000 có 1 triệu số. LoRA với hạng 8 thay phần cần học bằng hai ma trận 1.000 × 8 và 8 × 1.000, tức 16.000 số, còn **1,6%**. Nhờ vậy vừa với GPU nhỏ, và file kết quả rất nhẹ.

## 6. Tự chạy model bằng vLLM

GPU đắt nên phải giữ nó luôn bận. Hai ý tưởng làm vLLM nhanh:

- **Continuous batching:** request nào xong thì rời đi, request mới vào thế chỗ ngay, không đợi cả nhóm xong. Giống nhà hàng xếp khách vào bàn trống, thay vì đợi cả phòng ăn xong mới đón lượt mới.
- **Quản lý bộ nhớ theo trang (PagedAttention):** phần bộ nhớ tạm của mỗi câu được chia khối nhỏ, ít lãng phí nên phục vụ được nhiều câu cùng lúc hơn.

Đánh đổi: phục vụ càng nhiều người cùng lúc thì **thông lượng** tổng tăng, nhưng mỗi người thấy chữ ra chậm hơn.

Tự chạy có rẻ hơn không? GPU tính tiền theo giờ, kể cả lúc rảnh. Chỉ rẻ khi tải đủ lớn và đều. Lý do chính đáng khác là dữ liệu không được phép rời khỏi hệ thống của bạn.

## 7. Công nghệ trong bài

### GitHub Actions cho eval tốn tiền

**Chữa nỗi đau:** sửa một câu prompt, câu khác hỏng, và CI vẫn xanh.

| Nút vặn | Để làm gì | Bẫy |
| --- | --- | --- |
| **Bộ lọc `paths`** | Chỉ chạy khi prompt, model hoặc tài liệu đổi | Job bắt buộc mà bị bỏ qua thì PR kẹt mãi. Cho job luôn chạy và tự thoát sớm |
| **Secret** | Đưa API key vào job | PR từ fork không có secret, và nên giữ như vậy |
| **`concurrency`** | Hủy lần chạy cũ khi có commit mới | Quên thì trả tiền cho kết quả không ai xem |

**`pull_request_target`** chạy với secret và quyền của repo gốc. Nếu workflow đó tải code của PR về rồi chạy, người lạ chỉ cần mở PR là chạy được code của họ bên cạnh key của bạn.

### Tính tiền trước khi bật

```text
33 câu × 3 lần × 2 bản = 198 lời gọi, cộng thêm lời gọi của judge
```

Nhân với chi phí mỗi câu đo ở Ngày 10. Lưu lại kết quả của bản đang chạy thì bớt được một nửa. Lỗi 429 hay mất mạng phải báo là "chưa chấm được", không được tính là đậu.

### Phương án rẻ: ML thường trên embedding

Đổi mỗi câu thành vector rồi train hồi quy logistic bằng scikit-learn. Vài chục tới vài trăm câu có nhãn là đủ để thử. Nó trả lời rất nhanh, gần như không tốn tiền mỗi câu, và cho ra xác suất để biết khi nào nên chuyển cho người hoặc cho LLM. Luôn đo phương án này trước khi nghĩ tới fine-tune.

### PEFT: thư viện để làm LoRA

[PEFT](https://huggingface.co/docs/peft) của Hugging Face gắn phần bổ sung nhỏ vào model có sẵn. Bạn sẽ gặp ba từ:

- **`r`** là hạng, tức kích thước phần được học. Lớn hơn thì học được nhiều hơn, và dễ học vẹt hơn khi ít dữ liệu.
- **Adapter** là file kết quả, rất nhẹ, phải dùng cùng đúng model gốc.
- **QLoRA** nén model gốc xuống 4 bit để vừa GPU nhỏ.

Phải chấm trên tập test mà nó chưa từng thấy, và so với phương án ML thường trên **cùng tập đó**.

### vLLM: chạy và đo

vLLM mở một API theo kiểu OpenAI, nên app chỉ cần đổi địa chỉ. Khi đo, hãy tăng số người dùng cùng lúc, ví dụ 1, 8, 32, và ghi hai con số: TTFT mỗi người thấy, và tổng token mỗi giây. Con số thứ hai tăng trong khi con số thứ nhất xấu đi chính là đánh đổi đã nói ở trên.

GPU thuê theo giờ vẫn tính tiền khi bạn ngủ. Đặt báo thức để tắt máy.

## Tự kiểm tra

1. Không ai đổi gì mà chất lượng tụt. Kể hai nguyên nhân.
2. Vì sao không sửa thẳng vào `v1.md`?
3. Eval đỏ, chạy lại thì xanh. Có merge không?
4. Shop đổi chính sách mỗi tháng. RAG hay fine-tune?
5. Khi nào tự chạy model rẻ hơn gọi API?

<details>
<summary>Đáp án</summary>

1. Nhà cung cấp đổi model, tài liệu đổi, hoặc người dùng bắt đầu hỏi kiểu khác.
2. Mất mốc để quay lại, và trace cũ ghi `v1` không còn đúng nội dung đã dùng.
3. Chưa. Xem câu nào chập chờn, chạy lặp lấy đa số, rồi quyết định theo luật đã đặt trước.
4. RAG. Đổi tài liệu là xong.
5. Khi tải lớn và đều, GPU gần như luôn bận.

</details>

---

[Ngày 14](README.md) · [Tiếp: trắc nghiệm trên web →](README.md#trắc-nghiệm-và-thực-hành-trên-web)
