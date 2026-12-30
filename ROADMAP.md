# Roadmap

**Đang làm:** [Trợ lý tài liệu database](projects/02-knowledge-assistant.md). Mỗi ngày đi theo ba bước: học lý thuyết, làm trắc nghiệm trên web, rồi thực hành trong project bằng cách gặp nỗi đau trước và chữa sau.

## Lịch 15 ngày

Bắt đầu **31/12/2026**, xong **14/01/2027**. Ngày bắt đầu là giả định, vì bạn chưa chốt. Bắt đầu muộn hơn thì dời cả bảng theo đúng số ngày đó, thứ tự bài giữ nguyên.

| Ngày | Bài | Nội dung |
|---|---|---|
| Thứ Năm, 31/12/2026 | [Ngày 1](days/day-01/README.md) | API, log, metric |
| Thứ Sáu, 01/01/2027 | [Ngày 2](days/day-02/README.md) | Docker và CI |
| Thứ Bảy, 02/01/2027 | [Ngày 3](days/day-03/README.md) | Deploy, rollback, Terraform |
| Chủ nhật, 03/01/2027 | [Ngày 4](days/day-04/README.md) | Thí nghiệm, registry, dữ liệu |
| Thứ Hai, 04/01/2027 | [Ngày 5](days/day-05/README.md) | Pipeline và gate cho model |
| Thứ Ba, 05/01/2027 | [Ngày 6](days/day-06/README.md) | SLO, canary, shadow |
| Thứ Tư, 06/01/2027 | [Ngày 7](days/day-07/README.md) | Giám sát, drift, train lại |
| Thứ Năm, 07/01/2027 | [Ngày 8](days/day-08/README.md) | RAG baseline, đo trước |
| Thứ Sáu, 08/01/2027 | [Ngày 9](days/day-09/README.md) | Cải thiện retrieval, chấm câu trả lời |
| Thứ Bảy, 09/01/2027 | [Ngày 10](days/day-10/README.md) | Tracing |
| Chủ nhật, 10/01/2027 | [Ngày 11](days/day-11/README.md) | Gateway, độ tin cậy, chi phí |
| Thứ Hai, 11/01/2027 | [Ngày 12](days/day-12/README.md) | Bảo mật và red team |
| Thứ Ba, 12/01/2027 | [Ngày 13](days/day-13/README.md) | Agent, MCP, quyền dùng tool |
| Thứ Tư, 13/01/2027 | [Ngày 14](days/day-14/README.md) | Release LLM, fine-tune, vLLM |
| Thứ Năm, 14/01/2027 | [Ngày 15](days/day-15/README.md) | Game day và tổng ôn |

Lịch này không có ngày nghỉ. Trễ một ngày thì làm phần lõi của bài đó: lý thuyết, trắc nghiệm, và bước 1 đến 4 của phần thực hành. Phần "Đi xa hơn" để sau. Sau 14/01/2027 thì quay lại các mốc của project.

## Tám mốc của project

Code nằm ở repo [db-docs-assistant](https://github.com/cuongpluss11/db-docs-assistant). Xây theo [đặc tả](https://github.com/cuongpluss11/db-docs-assistant/blob/main/docs/spec.md). Mốc 4A và 4B được chèn thêm cho phần tư vấn chọn DBMS.

| Mốc | Việc | Kết quả | Học trước |
|---|---|---|---|
| 1 | [Hỏi được, tìm được, chấm được](https://github.com/cuongpluss11/AI-OPS-LAB/issues/17) | Có bản chạy được từ đầu tới cuối trên máy bạn, dù còn đơn giản. | [Ngày 8](days/day-08/README.md) |
| 2 | [Đóng gói và đưa lên mạng](https://github.com/cuongpluss11/AI-OPS-LAB/issues/18) | Người khác mở một URL là dùng được, hỏng thì quay lại được. | [Ngày 1](days/day-01/README.md), [Ngày 2](days/day-02/README.md), [Ngày 3](days/day-03/README.md) |
| 3 | [Tìm tốt hơn, có số chứng minh](https://github.com/cuongpluss11/AI-OPS-LAB/issues/19) | Hỏi tiếng Việt cũng ra đúng tài liệu tiếng Anh. | [Ngày 8](days/day-08/README.md), [Ngày 9](days/day-09/README.md) |
| 4 | [Chấm câu trả lời](https://github.com/cuongpluss11/AI-OPS-LAB/issues/20) | Biết câu trả lời sai là do tìm kiếm hay do model. | [Ngày 9](days/day-09/README.md), [Ngày 14](days/day-14/README.md) |
| 4A | [Tư vấn DBMS, hồ sơ và luật](https://github.com/cuongpluss11/AI-OPS-LAB/issues/25) | Kể về dự án thì trợ lý hỏi đúng phần còn thiếu. | [12 điều phải hỏi](projects/02-dbms-advisor.md#12-điều-phải-hỏi) |
| 4B | [Tư vấn DBMS, đề xuất có nguồn](https://github.com/cuongpluss11/AI-OPS-LAB/issues/26) | Đề xuất có lý do, cái giá phải trả và dự án tương tự. | [Ngày 14](days/day-14/README.md) |
| 5 | [Nhìn thấy bên trong](https://github.com/cuongpluss11/AI-OPS-LAB/issues/21) | Mở một câu trả lời chậm hoặc sai là thấy ngay bước gây lỗi. | [Ngày 1](days/day-01/README.md), [Ngày 7](days/day-07/README.md), [Ngày 10](days/day-10/README.md) |
| 6 | [Chịu được sự cố](https://github.com/cuongpluss11/AI-OPS-LAB/issues/22) | Provider sập thì người dùng vẫn nhận được thứ có ích. | [Ngày 6](days/day-06/README.md), [Ngày 11](days/day-11/README.md) |
| 7 | [Chịu được tấn công](https://github.com/cuongpluss11/AI-OPS-LAB/issues/23) | Tài liệu bị cài lệnh độc thì hệ thống vẫn không làm theo. | [Ngày 12](days/day-12/README.md) |
| 8 | [Hoàn thiện cho CV](https://github.com/cuongpluss11/AI-OPS-LAB/issues/24) | Người khác chạy được mà không cần hỏi bạn. | [Ngày 14](days/day-14/README.md), [Ngày 15](days/day-15/README.md) |

Mỗi mốc phải có đủ bốn thứ mới tính là xong:

1. Một thứ chạy được.
2. Một con số đo được.
3. Một lỗi thật đã gặp và cách sửa.
4. Bạn giải thích được trong 2 phút, không nhìn tài liệu.

**Theo dõi tiến độ:** mỗi mốc một [issue](https://github.com/cuongpluss11/AI-OPS-LAB/issues), gom trong [milestones](https://github.com/cuongpluss11/AI-OPS-LAB/milestones). Issue của 15 ngày vẫn mở để ghi lại phần nào đã học, không cần làm hết.

## Học với AI mà vẫn hiểu bản chất

Code phần lớn do AI viết. Việc của bạn là biết cần gì, kiểm tra được nó đúng, và sửa được khi nó hỏng. Mỗi mốc đi theo sáu bước:

1. **Hiểu:** đọc lý thuyết, đóng lại, tự kiểm tra, rồi làm trắc nghiệm trên web.
2. **Đoán:** viết ra bạn nghĩ kết quả sẽ thế nào, trước khi chạy.
3. **Giao việc:** dùng phần "Giao cho AI" trong bài, sửa theo ý bạn. Mỗi lần một bước.
4. **Đọc:** xem hết diff. Dòng nào không hiểu thì hỏi AI "bỏ dòng này đi thì hỏng gì?", rồi bỏ thử.
5. **Phá:** làm hỏng có chủ đích, tìm lỗi bằng log, metric, trace.
6. **Kể lại:** giải thích thành tiếng trong 2 phút. Chỗ nào ngập ngừng là chỗ chưa hiểu.

Dấu hiệu đang học sai: test xanh mà bạn không nói được test đó kiểm tra gì.

## 15 bài lý thuyết

Mỗi bài có lý thuyết trong repo, kèm link tới đúng bài trắc nghiệm và thực hành trên [DevOps Peach](https://devopsforpeach.dev/) và [AIOps Peach](https://aiops.devopsforpeach.dev/), làm ngay trên trình duyệt. Học theo thứ tự cũng được, hoặc học đúng những bài mà mốc đang làm cần tới.

Phần thực hành dùng hai project. **Trợ lý tài liệu database** đi suốt Ngày 1 đến 3 và 8 đến 15. **Dự báo nhu cầu taxi** dùng cho Ngày 4 đến 7, vì cần một model tự train. Trong mỗi project, bài sau thường dùng kết quả của bài trước.

### Phần 1: Nền tảng Ops

| Ngày | Nội dung | Nỗi đau sẽ gặp | Trắc nghiệm | Thực hành |
|---|---|---|---|---|
| [1](days/day-01/README.md) | API, log, metric | API báo lỗi cho người dùng mà bạn không biết gì | [Làm](days/day-01/README.md#trắc-nghiệm-và-thực-hành-trên-web) | [Làm](days/day-01/3-practice.md) |
| [2](days/day-02/README.md) | Docker và CI | Máy bạn chạy được, máy khác thì không | [Làm](days/day-02/README.md#trắc-nghiệm-và-thực-hành-trên-web) | [Làm](days/day-02/2-practice.md) |
| [3](days/day-03/README.md) | Deploy, rollback, Terraform | Bản mới hỏng và không có đường lui | [Làm](days/day-03/README.md#trắc-nghiệm-và-thực-hành-trên-web) | [Làm](days/day-03/2-practice.md) |

**Gate:** Đẩy một thay đổi lên `main` thì service tự cập nhật. Quay lại bản cũ được trong 5 phút.

### Phần 2: MLOps

| Ngày | Nội dung | Nỗi đau sẽ gặp | Trắc nghiệm | Thực hành |
|---|---|---|---|---|
| [4](days/day-04/README.md) | Thí nghiệm, registry, dữ liệu | Con số đẹp hôm qua, hôm nay không làm lại được | [Làm](days/day-04/README.md#trắc-nghiệm-và-thực-hành-trên-web) | [Làm](days/day-04/2-practice.md) |
| [5](days/day-05/README.md) | Pipeline và gate cho model | Máy tự train lúc nửa đêm và đưa model hỏng lên | [Làm](days/day-05/README.md#trắc-nghiệm-và-thực-hành-trên-web) | [Làm](days/day-05/2-practice.md) |
| [6](days/day-06/README.md) | SLO, canary, shadow | Đổi model cho tất cả mọi người cùng một lúc | [Làm](days/day-06/README.md#trắc-nghiệm-và-thực-hành-trên-web) | [Làm](days/day-06/2-practice.md) |
| [7](days/day-07/README.md) | Giám sát, drift, train lại | Mọi biểu đồ đều xanh, còn model thì đã hỏng | [Làm](days/day-07/README.md#trắc-nghiệm-và-thực-hành-trên-web) | [Làm](days/day-07/2-practice.md) |

**Gate:** Dùng dữ liệu tháng 4/2020 thì alert bắn, model được train lại, model kém bị chặn. Rubric từ 8/16.

Xong phần này thì đọc [một hệ thống MLOps thật trên AWS](docs/case-study-sagemaker.md) để thấy bốn ngày vừa rồi ghép lại ra sao.

### Phần 3: LLMOps

| Ngày | Nội dung | Nỗi đau sẽ gặp | Trắc nghiệm | Thực hành |
|---|---|---|---|---|
| [8](days/day-08/README.md) | RAG baseline, đo trước | LLM trả lời sai với giọng rất chắc chắn | [Làm](days/day-08/README.md#trắc-nghiệm-và-thực-hành-trên-web) | [Làm](days/day-08/2-practice.md) |
| [9](days/day-09/README.md) | Cải thiện retrieval, chấm câu trả lời | Sửa xong thấy "có vẻ hay hơn", thật ra tệ đi | [Làm](days/day-09/README.md#trắc-nghiệm-và-thực-hành-trên-web) | [Làm](days/day-09/2-practice.md) |
| [10](days/day-10/README.md) | Tracing | Trợ lý chậm, nhưng chậm ở bước nào? | [Làm](days/day-10/README.md#trắc-nghiệm-và-thực-hành-trên-web) | [Làm](days/day-10/2-practice.md) |
| [11](days/day-11/README.md) | Gateway, độ tin cậy, chi phí | Nhà cung cấp LLM treo và kéo sập cả hệ thống | [Làm](days/day-11/README.md#trắc-nghiệm-và-thực-hành-trên-web) | [Làm](days/day-11/2-practice.md) |
| [12](days/day-12/README.md) | Bảo mật và red team | Tài liệu của bạn quay lại lừa người dùng | [Làm](days/day-12/README.md#trắc-nghiệm-và-thực-hành-trên-web) | [Làm](days/day-12/2-practice.md) |
| [13](days/day-13/README.md) | Agent, MCP, quyền dùng tool | Cho trợ lý quyền chạy SQL, và nó xóa mất bảng | [Làm](days/day-13/README.md#trắc-nghiệm-và-thực-hành-trên-web) | [Làm](days/day-13/2-practice.md) |
| [14](days/day-14/README.md) | Release LLM, fine-tune, vLLM | Sửa một câu trong prompt, hỏng những câu không ngờ tới | [Làm](days/day-14/README.md#trắc-nghiệm-và-thực-hành-trên-web) | [Làm](days/day-14/2-practice.md) |
| [15](days/day-15/README.md) | Game day và tổng ôn | Có đủ đồ nghề mà vẫn luống cuống khi có sự cố | [Làm](days/day-15/README.md#trắc-nghiệm-và-thực-hành-trên-web) | [Làm](days/day-15/2-practice.md) |

**Gate:** Tìm được nguyên nhân một câu trả lời sai bằng trace. Injection bị chặn. Provider sập thì vẫn trả lời được. Rubric từ 10/16.

## Ba project cho CV

Trợ lý tài liệu database làm trước. Hai project còn lại chọn sau, khi đã xong tám mốc.

| Thứ tự | Project | Dùng lại kiến thức của ngày |
|---|---|---|
| 1 | [ML Platform](projects/01-ml-platform.md) | 1 đến 7 |
| 2 | [Trợ lý tài liệu database](projects/02-knowledge-assistant.md) | 8 đến 14 |
| 3 | [Support Copilot](projects/03-support-copilot.md) | Tất cả |

Đây là bộ mặc định. [Danh sách gợi ý](projects/ideas.md) có thêm năm đề đáng làm và bộ ba project khuyên dùng cho vị trí LLMOps.

Khung gốc trải nội dung này trong 24 tuần, khoảng 240 giờ. 15 bài ở trên tóm lại từng chủ đề, còn thành thạo đến từ các project. Kubernetes và feature store để sau, đúng như khung gốc khuyên. Bản gốc nằm trong [docs/reference](docs/reference/MLOps-LLMOps-Roadmap-2026.md).
