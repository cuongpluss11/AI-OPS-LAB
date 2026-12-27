# Roadmap

**Đang làm:** [Trợ lý tài liệu database](projects/02-knowledge-assistant.md). Mỗi mốc đi theo ba bước: học lý thuyết, làm trắc nghiệm và thực hành trên web, rồi áp dụng vào project.

## Tám mốc của project

| Mốc | Việc | Kết quả | Học trước |
|---|---|---|---|
| 1 | [Hỏi được, tìm được, chấm được](https://github.com/cuongpluss11/AI-OPS-LAB/issues/17) | Có bản chạy được từ đầu tới cuối trên máy bạn, dù còn đơn giản. | [Ngày 8](days/day-08/README.md) |
| 2 | [Đóng gói và đưa lên mạng](https://github.com/cuongpluss11/AI-OPS-LAB/issues/18) | Người khác mở một URL là dùng được, hỏng thì quay lại được. | [Ngày 1](days/day-01/README.md), [Ngày 2](days/day-02/README.md), [Ngày 3](days/day-03/README.md) |
| 3 | [Tìm tốt hơn, có số chứng minh](https://github.com/cuongpluss11/AI-OPS-LAB/issues/19) | Hỏi tiếng Việt cũng ra đúng tài liệu tiếng Anh. | [Ngày 8](days/day-08/README.md), [Ngày 9](days/day-09/README.md) |
| 4 | [Chấm câu trả lời](https://github.com/cuongpluss11/AI-OPS-LAB/issues/20) | Biết câu trả lời sai là do tìm kiếm hay do model. | [Ngày 9](days/day-09/README.md), [Ngày 14](days/day-14/README.md) |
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

### Phần 1: Nền tảng Ops

| Ngày | Nội dung | Mục tiêu | Trắc nghiệm |
|---|---|---|---|
| [1](days/day-01/README.md) | API, log, metric | Hiểu Ops là gì, API hoạt động ra sao, và làm sao biết nó còn tốt. | [Làm](days/day-01/README.md#trắc-nghiệm-và-thực-hành-trên-web) |
| [2](days/day-02/README.md) | Docker và CI | Mỗi commit được kiểm tra và đóng gói giống hệt nhau trên mọi máy. | [Làm](days/day-02/README.md#trắc-nghiệm-và-thực-hành-trên-web) |
| [3](days/day-03/README.md) | Deploy, rollback, Terraform | Merge là lên mạng, hỏng là quay lại được. | [Làm](days/day-03/README.md#trắc-nghiệm-và-thực-hành-trên-web) |

**Gate:** Đẩy một thay đổi lên `main` thì service tự cập nhật. Quay lại bản cũ được trong 5 phút.

### Phần 2: MLOps

| Ngày | Nội dung | Mục tiêu | Trắc nghiệm |
|---|---|---|---|
| [4](days/day-04/README.md) | Thí nghiệm, registry, dữ liệu | Mọi con số đều truy ngược được về code, tham số và dữ liệu. | [Làm](days/day-04/README.md#trắc-nghiệm-và-thực-hành-trên-web) |
| [5](days/day-05/README.md) | Pipeline và gate cho model | Một lệnh chạy hết pipeline, model kém không lọt qua. | [Làm](days/day-05/README.md#trắc-nghiệm-và-thực-hành-trên-web) |
| [6](days/day-06/README.md) | SLO, canary, shadow | Đưa model mới ra thật mà không đánh cược toàn bộ traffic. | [Làm](days/day-06/README.md#trắc-nghiệm-và-thực-hành-trên-web) |
| [7](days/day-07/README.md) | Giám sát, drift, train lại | Biết model tệ đi trước khi người dùng báo. | [Làm](days/day-07/README.md#trắc-nghiệm-và-thực-hành-trên-web) |

**Gate:** Dùng dữ liệu tháng 4/2020 thì alert bắn, model được train lại, model kém bị chặn. Rubric từ 8/16.

### Phần 3: LLMOps

| Ngày | Nội dung | Mục tiêu | Trắc nghiệm |
|---|---|---|---|
| [8](days/day-08/README.md) | RAG baseline, đo trước | Có câu trả lời kèm trích dẫn và có số đo. | [Làm](days/day-08/README.md#trắc-nghiệm-và-thực-hành-trên-web) |
| [9](days/day-09/README.md) | Cải thiện retrieval, chấm câu trả lời | Mỗi thay đổi có con số trước và sau. | [Làm](days/day-09/README.md#trắc-nghiệm-và-thực-hành-trên-web) |
| [10](days/day-10/README.md) | Tracing | Mở một câu trả lời sai và thấy ngay bước gây lỗi. | [Làm](days/day-10/README.md#trắc-nghiệm-và-thực-hành-trên-web) |
| [11](days/day-11/README.md) | Gateway, độ tin cậy, chi phí | Provider sập thì người dùng vẫn được trả lời. | [Làm](days/day-11/README.md#trắc-nghiệm-và-thực-hành-trên-web) |
| [12](days/day-12/README.md) | Bảo mật và red team | Tìm ra lỗ hổng trước khi người khác tìm ra. | [Làm](days/day-12/README.md#trắc-nghiệm-và-thực-hành-trên-web) |
| [13](days/day-13/README.md) | Agent, MCP, quyền dùng tool | Agent làm được việc nhưng không vượt quyền. | [Làm](days/day-13/README.md#trắc-nghiệm-và-thực-hành-trên-web) |
| [14](days/day-14/README.md) | Release LLM, fine-tune, vLLM | Đổi prompt hay model cũng an toàn như đổi code. | [Làm](days/day-14/README.md#trắc-nghiệm-và-thực-hành-trên-web) |
| [15](days/day-15/README.md) | Game day và tổng ôn | Chứng minh bạn vận hành được trước khi bắt tay vào project. | [Làm](days/day-15/README.md#trắc-nghiệm-và-thực-hành-trên-web) |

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
