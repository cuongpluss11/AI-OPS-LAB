# Lý thuyết Ngày 15: Game day và tổng ôn

Phần 3: LLMOps · Đọc xong thì làm [trắc nghiệm trên web](README.md#trắc-nghiệm-và-thực-hành-trên-web) · Khoảng 1 giờ, theo ước lượng

Hôm nay xoay quanh một câu hỏi: **lúc có sự cố thật, bạn có xử lý được không, hay chỉ đọc hiểu được cách xử lý?** Hai thứ đó khác nhau, và chỉ có diễn tập mới cho biết.

## 1. Game day là gì

Game day là buổi **cố tình gây sự cố** trong môi trường an toàn để luyện phản xạ. Giống diễn tập cháy: mục đích không phải là dập lửa giỏi, mà là phát hiện lối thoát hiểm đang bị khóa.

Thứ cần tìm là **lỗ hổng của hệ thống và quy trình**: cảnh báo không bắn, runbook thiếu bước, không ai biết mật khẩu ở đâu.

## 2. Vòng đời của một sự cố

```text
bắt đầu hỏng → phát hiện → khoanh vùng → giảm thiệt hại → sửa gốc → rút kinh nghiệm
      └── thời gian phát hiện ──┘                 │
      └────────── thời gian khôi phục ────────────┘
```

- **Thời gian phát hiện:** dài thì thiếu cảnh báo.
- **Thời gian khôi phục:** dài thì thiếu runbook, hoặc rollback khó.

Hai con số này chỉ ra đúng chỗ cần đầu tư.

### Mức độ

| Mức | Nghĩa | Ví dụ |
| --- | --- | --- |
| SEV-1 | Mọi người không dùng được, hoặc lộ dữ liệu | `/predict` chết hẳn. Khách xem được đơn của người khác |
| SEV-2 | Nhiều người bị ảnh hưởng, hoặc có cách đi vòng | Trợ lý chạy ở chế độ trả tài liệu |
| SEV-3 | Nhỏ, chờ tới giờ làm việc được | Một ô trên dashboard bị trống |

Lộ dữ liệu luôn là mức cao nhất, dù hệ thống vẫn "chạy tốt".

## 3. Trong lúc có sự cố

1. **Giảm thiệt hại trước, tìm nguyên nhân sau.** Rollback, tắt tính năng, chuyển dự phòng.
2. **Ghi mốc giờ liên tục.** Trí nhớ lúc căng thẳng rất tệ.
3. **Mỗi lần đổi một thứ.** Đổi ba thứ mà hết lỗi thì không biết nhờ cái nào, và có thể đã gieo lỗi mới.
4. **Nói ra giả thuyết và cách bác bỏ nó.** "Tôi nghĩ do database chậm. Nếu đúng thì span retrieval phải dài." Rồi mới đi xem.
5. **Báo cho người bị ảnh hưởng**, kể cả khi chưa biết nguyên nhân.

Bẫy tâm lý lớn nhất là bám vào giả thuyết đầu tiên và chỉ tìm bằng chứng ủng hộ nó. Vì vậy mới cần điều số 4.

### Thứ tự nhìn

| Hỏi | Xem | Học ở |
| --- | --- | --- |
| Có ảnh hưởng người dùng không? | Tỷ lệ lỗi, p95 theo SLO | Ngày 1, 6 |
| Vừa đổi gì? | Lịch sử deploy, alias model, phiên bản prompt | Ngày 3, 4, 14 |
| Bước nào hỏng? | Trace | Ngày 10 |
| Vì sao? | Log theo `request_id` | Ngày 1 |
| Dữ liệu có lạ không? | Drift | Ngày 7 |

## 4. Postmortem không đổ lỗi

"Anh A gõ nhầm lệnh" không phải là nguyên nhân gốc. Hãy hỏi tiếp: *vì sao một lệnh gõ nhầm lại xóa được dữ liệu thật?* Người thì luôn có lúc sai. Hệ thống phải chịu được việc đó.

Đổ lỗi còn gây hại lâu dài: lần sau mọi người sẽ giấu.

Postmortem tốt có:

- **Dòng thời gian** bằng giờ thật.
- **Ảnh hưởng** bằng con số.
- **Nguyên nhân**, thường là vài điều cộng lại, hiếm khi chỉ có một.
- **Điều may mắn.** Lần này thoát nhờ may, thì lần sau có thể không.
- **Việc sẽ làm**, có người nhận và có hạn. "Sẽ cẩn thận hơn" không phải là việc làm được.

Kiểm tra từng việc sẽ làm bằng câu: *nếu việc này đã xong từ trước, sự cố có xảy ra không, hay ít ra có ngắn hơn không?*

## 5. Bức tranh của 15 ngày

Mọi thứ bạn học quy về **một vòng lặp**, áp dụng cho ba loại vật khác nhau:

| | Code | Model | Prompt |
| --- | --- | --- | --- |
| Có phiên bản | Git, image SHA | Registry | File, `PROMPT_VERSION` |
| Cổng chặn | Test, CI | Gate champion | Eval trong CI |
| Đưa ra từ từ | Revision 0% traffic | Canary 10% | Canary prompt |
| Theo dõi | Lỗi, độ trễ | Drift, MAE so baseline | Trace, chi phí, judge |
| Quay lại | Đổi traffic | Dời alias | Đổi biến |

Nếu chỉ nhớ một thứ sau 15 ngày, hãy nhớ bảng này. Gặp loại vật mới, bạn chỉ cần hỏi năm câu ở cột đầu.

## 6. Công nghệ trong bài

### Bộ đồ nghề khi có sự cố, và thứ tự dùng

Hôm nay không có công cụ mới. Việc cần học là mở đúng thứ, đúng lúc:

| Câu hỏi | Mở | Học ở |
| --- | --- | --- |
| Có hỏng thật không, bao nhiêu người? | Dashboard Grafana | Ngày 2, 7 |
| Vừa đổi gì? | Lịch sử deploy, `PROMPT_VERSION`, alias của model | Ngày 3, 4, 14 |
| Quay lại được không? | `rollback.sh`, dời alias, đổi biến | Ngày 3, 4, 14 |
| Hỏng ở bước nào? | Trace trong Langfuse | Ngày 10 |
| Vì sao? | Log, lọc theo `request_id` hoặc `trace_id` | Ngày 1 |
| Nhà cung cấp có sao không? | Metric theo model, trạng thái cooldown | Ngày 11 |

Để ý thứ tự: **quay lại** đứng trước **tìm nguyên nhân**.

### Chaos engineering: chủ động phá

Game day là dạng nhỏ của chaos engineering, tức cố tình gây lỗi để kiểm tra hệ thống và con người. Có ba điều để việc phá không thành sự cố thật:

1. **Viết giả thuyết trước:** "tắt nhà cung cấp chính thì người dùng vẫn nhận được danh sách tài liệu".
2. **Giới hạn phạm vi:** chỉ môi trường trên máy bạn.
3. **Có sẵn cách hoàn tác** và thử nó trước khi phá.

### Script gây lỗi cần có đôi

Mỗi `N.sh` gây lỗi phải có `undo-N.sh`. Nhờ AI viết và không cho bạn xem thì mới giống thật. Chạy tải nhẹ suốt buổi, vì không có traffic thì metric không có gì để hiện.

### PRR: danh sách hỏi trước khi mở cửa

Production Readiness Review là bộ câu hỏi trước khi cho người dùng thật vào: ai trực, rollback mất bao lâu, cảnh báo dẫn tới runbook nào, hết tiền thì sao. Mục nào trả lời "không biết" chính là sự cố chưa xảy ra. Repo có sẵn [mẫu PRR](../../docs/templates/prr.md).

## Tự kiểm tra

1. Vì sao rollback trước khi biết nguyên nhân?
2. Thời gian phát hiện 40 phút, khôi phục thêm 3 phút. Nên đầu tư vào đâu?
3. "Nguyên nhân: lập trình viên bất cẩn." Viết lại câu này.
4. Trợ lý lộ đơn hàng của người khác, API không có lỗi nào. Mức nào?
5. Kể năm câu hỏi để vận hành an toàn một thứ hay thay đổi.

<details>
<summary>Đáp án</summary>

1. Người dùng đang chịu thiệt từng phút. Log và trace vẫn còn đó để điều tra sau.
2. Vào cảnh báo và giám sát. Khôi phục đã rất nhanh.
3. Ví dụ: "Thiếu biến môi trường không bị phát hiện, vì smoke test không gọi `/predict`."
4. SEV-1.
5. Có phiên bản không, cổng nào chặn bản xấu, đưa ra từ từ thế nào, theo dõi bằng gì, quay lại ra sao.

</details>

---

[Ngày 15](README.md) · [Tiếp: trắc nghiệm trên web →](README.md#trắc-nghiệm-và-thực-hành-trên-web)
