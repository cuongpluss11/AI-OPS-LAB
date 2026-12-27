# Ops là gì? Nền tảng trước mọi thứ khác

Phần 1: Nền tảng Ops · Đọc đầu tiên, trước [REST API](1-rest.md) · Khoảng 45 phút, theo ước lượng

**Ops là phần việc giữ cho phần mềm chạy đúng, sau khi nó đã được viết xong.** DevOps, MLOps và LLMOps đều là câu trả lời cho cùng một câu hỏi: làm sao thay đổi hệ thống thường xuyên mà không làm hỏng nó? Chúng khác nhau ở thứ bị thay đổi và cách phát hiện nó hỏng.

## 1. Ops là gì

Ops viết tắt của *operations*, nghĩa là vận hành.

Hãy hình dung một quán ăn. Nghĩ ra món mới là **phát triển** (development). Mở cửa đúng giờ, món ra đều tay, bếp cháy thì biết phải làm gì là **vận hành**. Món ngon mà hôm mở cửa hôm không thì khách vẫn bỏ đi.

Với phần mềm, vận hành gồm sáu việc:

| Việc | Câu hỏi phải trả lời | Trong lab |
| --- | --- | --- |
| Triển khai | Đưa bản mới lên bằng cách nào? | Ngày 2, 3 |
| Cấu hình | Máy thật khác máy dev ở đâu, mật khẩu để đâu? | Ngày 1, 3 |
| Giám sát | Hệ thống đang khỏe hay yếu? | Ngày 1, 7 |
| Xử lý sự cố | Hỏng thì ai làm gì, bao lâu sống lại? | Ngày 3, 15 |
| Chi phí, sức chứa | Khách tăng gấp đôi có chịu nổi không, tốn bao nhiêu? | Ngày 1, 11 |
| Bảo mật | Ai được làm gì? | Ngày 12, 13 |

### Vì sao chạy trên máy mình vẫn chưa đủ

Bạn chạy `make serve` và gọi `/predict` thấy ra số. Đó mới là lúc bắt đầu. Khi người khác dùng thật, sẽ có những chuyện máy bạn không gặp:

- Máy chủ có phiên bản Python khác, hoặc thiếu file model.
- 200 người gọi cùng lúc thay vì một mình bạn.
- 3 giờ sáng tiến trình chết, không ai ngồi nhìn terminal.
- Bản sửa hôm nay làm hỏng thứ hôm qua đang chạy.

Mỗi kỹ thuật Ops sinh ra để xử lý một chuyện như vậy. Gặp công cụ mới, hãy hỏi: *nó ngăn sự cố nào?*

## 2. Các từ cơ bản

### Môi trường

Môi trường là một nơi chạy phần mềm, gồm máy, thư viện, cấu hình và dữ liệu.

- **Development:** máy bạn. Hỏng không sao.
- **Staging:** bản sao gần giống thật, để thử lần cuối.
- **Production:** nơi người dùng thật sử dụng. Hỏng là có người chịu thiệt.

### Từ code tới người dùng

| Từ | Nghĩa | Ví dụ trong lab |
| --- | --- | --- |
| **Build** | Biến code thành thứ chạy được | Tạo Docker image |
| **Artifact** | Sản phẩm sinh ra, được lưu lại và có phiên bản | Docker image, `model.joblib` |
| **Deploy** | Đưa artifact vào một môi trường và chạy nó | Chạy image mới trên cloud |
| **Release** | Cho người dùng thật dùng bản mới | Chuyển 10% request sang bản mới |
| **Rollback** | Quay lại bản cũ đang tốt | Chạy lại image trước đó |

Deploy và release là hai việc khác nhau. Bản mới có thể đã nằm trên máy chủ (deploy) mà chưa ai được dùng (chưa release). Nhờ tách hai việc này, ta thử được bản mới trên máy thật mà chưa ảnh hưởng ai.

### Service và hạ tầng

- **Service:** chương trình chạy liên tục, chờ người khác gọi. API `/predict` là service. `make train` thì không, vì nó chạy xong rồi dừng, gọi là **job**.
- **Hạ tầng (infrastructure):** thứ nằm dưới service, gồm máy chủ, mạng, ổ đĩa, database.
- **Infrastructure as Code:** viết hạ tầng thành file rồi để công cụ dựng, thay vì bấm chuột trên trang cloud. Mất máy thì chạy lại file là có máy mới giống hệt. Terraform ở Ngày 3 làm việc này.

### Độ tin cậy

- **Sự cố (incident):** lúc dịch vụ không đạt mức người dùng cần.
- **Availability:** tỷ lệ thời gian dịch vụ dùng được. Mức 99,9% trong 30 ngày cho phép ngừng khoảng 43 phút.
- **SLO:** mục tiêu tự đặt, đo được. Ví dụ: 99% request trả lời dưới 200 ms trong 30 ngày.
- **Runbook:** bản hướng dẫn từng bước khi gặp một sự cố cụ thể.
- **Postmortem:** bản phân tích sau sự cố, tìm lỗ hổng của hệ thống chứ không tìm người để trách.

## 3. DevOps

### Vấn đề ban đầu

Trước đây nhiều công ty tách hai đội. Đội **Dev** được khen khi ra tính năng mới, nên muốn thay đổi nhiều. Đội **Ops** bị trách khi hệ thống sập, nên muốn thay đổi ít. Dev viết xong thì ném sang cho Ops. Hỏng thì hai bên đổ cho nhau.

Để an toàn, người ta gom thay đổi lại, vài tháng phát hành một lần. Nhưng như vậy lại nguy hiểm hơn: một lần có 200 thay đổi, hỏng thì không biết do cái nào.

### Lời giải

**DevOps là cách làm việc trong đó người viết phần mềm cũng chịu trách nhiệm khi nó chạy, và mọi bước lặp lại được tự động hóa.** Đây là cách làm việc. Cài Docker hay Jenkins chưa phải là làm DevOps.

Ý ngược với trực giác là: **thay đổi nhỏ và thường xuyên an toàn hơn thay đổi lớn và hiếm.** Đưa lên một thay đổi mà hỏng thì biết ngay thủ phạm, và quay lại cũng dễ.

Vòng lặp của DevOps:

```text
lên kế hoạch → code → build → test → deploy → vận hành → giám sát
      ↑                                                      │
      └────────── điều học được từ hệ thống thật ────────────┘
```

Mũi tên quay về là phần hay bị quên. Không giám sát thì không học được gì, và chỉ còn là đoán.

### CI và CD

- **CI, Continuous Integration:** mỗi lần đẩy code, máy tự kiểm tra bằng lint và test. Repo này đã có CI trong `.github/workflows/ci.yml`.
- **CD, Continuous Delivery:** code qua kiểm tra thì luôn sẵn sàng lên production, nhưng **người** bấm nút.
- **CD, Continuous Deployment:** qua kiểm tra thì **máy** tự đưa lên, không cần ai bấm.

### Đo xem làm DevOps có tốt không

DORA, nhóm nghiên cứu về DevOps của Google, dùng năm số đo:

| Nhóm | Số đo | Hỏi gì |
| --- | --- | --- |
| Tốc độ | Thời gian từ commit tới production | Một dòng sửa mất bao lâu mới tới người dùng? |
| Tốc độ | Tần suất deploy | Bao lâu đưa bản mới lên một lần? |
| Tốc độ | Thời gian khôi phục khi deploy lỗi | Bản mới hỏng thì bao lâu chạy lại bình thường? |
| Bất ổn | Tỷ lệ deploy gây lỗi | Bao nhiêu phần trăm lần deploy phải sửa gấp hoặc rollback? |
| Bất ổn | Tỷ lệ deploy ngoài kế hoạch | Bao nhiêu phần trăm lần deploy chỉ để chữa sự cố? |

Chỉ nhìn tốc độ thì dễ làm ẩu, nên phải xem cả hai nhóm. Định nghĩa gốc: [DORA metrics](https://dora.dev/guides/dora-metrics/).

## 4. MLOps

### Vì sao DevOps chưa đủ

Phần mềm thường chạy theo luật do người viết. Model thì học luật từ dữ liệu. Vì vậy có ba điểm khác:

1. **Hành vi đến từ ba thứ: code, dữ liệu và model.** Giữ nguyên code mà đổi dữ liệu train thì ra model khác. Chỉ lưu phiên bản code là chưa đủ để dựng lại kết quả.
2. **Không có đúng hay sai tuyệt đối.** Hàm cộng thì `2 + 2` phải ra 4. Model dự báo 14 chuyến mà thực tế 16 thì không gọi là bug. Phải chấm trên nhiều mẫu và so với baseline.
3. **Model tệ đi dù không ai sửa gì.** Thế giới đổi mà model vẫn nhớ thế giới cũ.

Điểm thứ ba nguy hiểm nhất vì nó **hỏng trong im lặng**. Model trong lab train bằng dữ liệu taxi tháng 1 và 2/2020. Sang tháng 4/2020, New York phong tỏa và số chuyến giảm mạnh. API vẫn trả 200, vẫn nhanh, log không có lỗi nào, nhưng con số dự báo sai. Bạn sẽ tự làm lại chuyện này ở Ngày 7.

### Định nghĩa

**MLOps là DevOps mở rộng cho hệ thống có model: quản lý thêm phiên bản của dữ liệu và model, kiểm tra chất lượng bằng số đo, và theo dõi để biết khi nào phải train lại.**

| Từ | Nghĩa |
| --- | --- |
| **Training** | Cho model học từ dữ liệu, ra file model |
| **Inference** (serving) | Dùng model đã train để dự đoán |
| **Experiment tracking** | Ghi lại mỗi lần train: code, tham số, dữ liệu, kết quả |
| **Model registry** | Kho chứa các phiên bản model, biết bản nào đang chạy thật |
| **Pipeline** | Chuỗi bước tự động: tải, kiểm tra, train, chấm, đăng ký |
| **Eval gate** | Cổng chặn model không đạt điểm |
| **Drift** | Dữ liệu hoặc quy luật thật lệch khỏi lúc train |
| **CT, Continuous Training** | Tự train lại khi có dữ liệu mới hoặc khi model tệ đi |

**Drift** có hai loại:

- **Data drift:** đầu vào thay đổi. Ví dụ: số chuyến hôm qua thường là 100, nay chỉ còn 5.
- **Concept drift:** quan hệ giữa đầu vào và kết quả thay đổi. Ví dụ: trước kia 18 giờ thứ Sáu là đông, nay cùng giờ đó lại vắng.

Google mô tả kỹ các mức tự động hóa trong [bài về MLOps](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning).

## 5. LLMOps

Với ứng dụng LLM, bạn thường **không train model** mà gọi model của người khác. Thứ bạn thay đổi hằng ngày là prompt, tài liệu đưa vào và cách ghép các bước. Từ đó sinh ra vấn đề mới:

| Vấn đề | Vì sao khó | Cách xử lý |
| --- | --- | --- |
| Đầu ra là văn bản tự do | Không so bằng dấu `==` được, cùng câu hỏi có thể ra câu trả lời khác | Bộ câu hỏi mẫu (golden set), LLM chấm điểm |
| **Hallucination:** bịa mà nghe rất thật | Người dùng khó nhận ra | **RAG:** tìm tài liệu trước rồi mới trả lời, kèm trích dẫn |
| Trả tiền theo token | Một vòng lặp lỗi cũng tốn tiền thật | Hạn mức, cache |
| Phụ thuộc nhà cung cấp | Họ sập hoặc đổi model, bạn chịu | Gateway, model dự phòng |
| **Prompt injection** | Văn bản đưa vào có thể chứa lệnh lừa model | Giới hạn quyền, lọc, red team |
| Một câu trả lời đi qua nhiều bước | Sai mà không biết sai ở bước nào | **Tracing:** ghi lại từng bước |

**LLMOps là vận hành ứng dụng dùng LLM: quản lý phiên bản của prompt và tài liệu, chấm chất lượng văn bản, và kiểm soát chi phí, độ an toàn.**

## 6. Đặt ba khái niệm cạnh nhau

Mỗi lớp giữ nguyên lớp trước rồi thêm vào. LLMOps vẫn cần CI, Docker và rollback.

| | DevOps | MLOps | LLMOps |
| --- | --- | --- | --- |
| Thứ thay đổi | Code, cấu hình | Thêm dữ liệu, model | Thêm prompt, tài liệu, nhà cung cấp |
| Kiểm tra | Test đúng hoặc sai | Thêm số đo như MAE, so baseline | Thêm golden set, LLM chấm |
| Kiểu hỏng đặc trưng | Lỗi 500, chậm, sập | Dự đoán lệch dần | Bịa, bị lừa, tốn tiền |
| Theo dõi thêm | Lỗi, độ trễ | Drift, sai số thật | Chất lượng câu trả lời, token, trace |
| Rollback cái gì | Bản code | Bản model | Prompt, model hoặc chỉ mục tài liệu |

**AIOps** là từ dễ nhầm. Nó nghĩa là *dùng* AI để giúp việc vận hành, ví dụ tự gom cảnh báo hay đoán nguyên nhân sự cố. MLOps thì ngược lại: vận hành *cho* AI. Repo tên là AI-OPS-LAB, nhưng nội dung chính là MLOps và LLMOps.

## 7. Năm nguyên tắc dùng lại mãi

1. **Tự động hóa việc lặp lại.** Người mệt thì quên bước, script thì không.
2. **Làm lại được (reproducible).** Cùng đầu vào phải ra cùng kết quả. File `uv.lock` khóa đúng phiên bản thư viện là để làm việc này.
3. **Đo trước khi sửa.** Không có số trước thì không biết đã tốt lên hay chưa.
4. **Thay đổi nhỏ, quay lại nhanh.** Không tránh được hết lỗi, nên hãy làm cho lỗi rẻ.
5. **Hỏng sớm và hỏng to.** API thiếu model thì nên dừng ngay lúc khởi động, thay vì chạy rồi trả lỗi cho khách.

Ngày 1 làm nguyên tắc 3 và 5: gắn log, metric và đo độ trễ. Phải nhìn thấy hệ thống trước rồi mới tự động hóa được nó.

## Tự kiểm tra

Đóng bài lại, trả lời bằng lời của bạn rồi mới mở đáp án.

1. Vì sao mỗi tuần deploy một thay đổi nhỏ lại an toàn hơn ba tháng deploy một lần?
2. API trả 200, nhanh, không có lỗi. Vì sao model vẫn có thể đang hỏng?
3. Deploy khác release ở đâu?
4. Hai lần train dùng cùng một commit nhưng ra hai model khác nhau. Nêu hai lý do có thể.
5. Chỉ sửa một câu trong prompt thì có cần kiểm tra lại không?

<details>
<summary>Đáp án</summary>

1. Hỏng thì biết ngay do thay đổi nào, phạm vi ảnh hưởng nhỏ và quay lại dễ.
2. Mã 200 chỉ nói code chạy xong. Nó không nói con số dự đoán đúng. Dữ liệu thật có thể đã lệch khỏi lúc train.
3. Deploy là đưa bản mới lên máy và chạy. Release là cho người dùng thật dùng nó.
4. Dữ liệu train khác nhau, tham số khác nhau, không cố định seed, hoặc phiên bản thư viện khác nhau.
5. Có. Với ứng dụng LLM, prompt quyết định hành vi như code, nên phải có phiên bản và chạy lại bộ câu hỏi mẫu.

</details>

---

[Ngày 1](README.md) · [Tiếp: REST API →](1-rest.md)
