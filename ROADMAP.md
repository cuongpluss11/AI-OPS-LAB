# Roadmap

**Chặng 1: 15 ngày thực hành**, 28/12/2026 đến 11/01/2027. Đi qua đủ các chủ đề của khung gốc, thực hành trên code mẫu trong `labs/`.

**Chặng 2: ba project cho CV**, sau ngày 15. Tự dựng từ đầu trong [projects](projects/README.md).

## Mỗi ngày bao nhiêu giờ?

Mỗi ngày có hai phần, theo ước lượng:

- **Phần lõi, khoảng 4 giờ:** đủ để hiểu và đi tiếp sang ngày sau.
- **Cả phần mở rộng, khoảng 6 đến 8 giờ:** đi đủ mọi chủ đề trong 15 ngày.

Không đủ giờ thì làm phần lõi trước, rồi quay lại phần mở rộng khi project cần tới. Bắt đầu ngày khác thì giữ nguyên thứ tự, chỉ dời lịch.

## Học với AI mà vẫn hiểu bản chất

Code phần lớn do AI viết. Việc của bạn là biết cần gì, kiểm tra được nó đúng, và sửa được khi nó hỏng. Mỗi ngày đi theo sáu bước:

1. **Hiểu:** đọc lý thuyết, đóng lại, trả lời phần tự kiểm tra bằng lời của mình.
2. **Đoán:** viết ra bạn nghĩ kết quả sẽ thế nào, trước khi chạy.
3. **Giao việc:** dùng phần "Giao cho AI" trong bài, sửa theo ý bạn. Mỗi lần một bước.
4. **Đọc:** xem hết diff. Dòng nào không hiểu thì hỏi AI "bỏ dòng này đi thì hỏng gì?", rồi bỏ thử.
5. **Phá:** làm hỏng có chủ đích, tìm lỗi bằng log, metric, trace.
6. **Kể lại:** giải thích thành tiếng trong 2 phút. Chỗ nào ngập ngừng là chỗ chưa hiểu.

Dấu hiệu đang học sai: test xanh mà bạn không nói được test đó kiểm tra gì.

**Theo dõi tiến độ:** mỗi ngày một [issue](https://github.com/cuongpluss11/AI-OPS-LAB/issues), tick ở đó. Trang [milestones](https://github.com/cuongpluss11/AI-OPS-LAB/milestones) cho biết mỗi phần đã xong bao nhiêu.

## Phần 1: Nền tảng Ops

| Ngày | Lịch | Nội dung | Mục tiêu |
|---|---|---|---|
| [1](days/day-01/README.md) | 28/12 | API, log, metric | Repo chạy trên máy bạn, API quan sát được và có số đo tải. |
| [2](days/day-02/README.md) | 29/12 | Docker và CI | Mỗi commit được kiểm tra và đóng gói giống hệt nhau trên mọi máy. |
| [3](days/day-03/README.md) | 30/12 | Deploy, rollback, Terraform | Merge là lên mạng, hỏng là quay lại được. |

**Gate:** Đẩy một thay đổi lên `main` thì service tự cập nhật. Quay lại bản cũ được trong 5 phút.

## Phần 2: MLOps

| Ngày | Lịch | Nội dung | Mục tiêu |
|---|---|---|---|
| [4](days/day-04/README.md) | 31/12 | Thí nghiệm, registry, dữ liệu | Mọi con số đều truy ngược được về code, tham số và dữ liệu. |
| [5](days/day-05/README.md) | 01/01 | Pipeline và gate cho model | Một lệnh chạy hết pipeline, model kém không lọt qua. |
| [6](days/day-06/README.md) | 02/01 | SLO, canary, shadow | Đưa model mới ra thật mà không đánh cược toàn bộ traffic. |
| [7](days/day-07/README.md) | 03/01 | Giám sát, drift, train lại | Biết model tệ đi trước khi người dùng báo. |

**Gate:** Dùng dữ liệu tháng 4/2020 thì alert bắn, model được train lại, model kém bị chặn. Rubric từ 8/16.

## Phần 3: LLMOps

| Ngày | Lịch | Nội dung | Mục tiêu |
|---|---|---|---|
| [8](days/day-08/README.md) | 04/01 | RAG baseline, đo trước | Có câu trả lời kèm trích dẫn và có số đo. |
| [9](days/day-09/README.md) | 05/01 | Cải thiện retrieval, chấm câu trả lời | Mỗi thay đổi có con số trước và sau. |
| [10](days/day-10/README.md) | 06/01 | Tracing | Mở một câu trả lời sai và thấy ngay bước gây lỗi. |
| [11](days/day-11/README.md) | 07/01 | Gateway, độ tin cậy, chi phí | Provider sập thì người dùng vẫn được trả lời. |
| [12](days/day-12/README.md) | 08/01 | Bảo mật và red team | Tìm ra lỗ hổng trước khi người khác tìm ra. |
| [13](days/day-13/README.md) | 09/01 | Agent, MCP, quyền dùng tool | Agent làm được việc nhưng không vượt quyền. |
| [14](days/day-14/README.md) | 10/01 | Release LLM, fine-tune, vLLM | Đổi prompt hay model cũng an toàn như đổi code. |
| [15](days/day-15/README.md) | 11/01 | Game day và tổng ôn | Chứng minh bạn vận hành được trước khi bắt tay vào project. |

**Gate:** Tìm được nguyên nhân một câu trả lời sai bằng trace. Injection bị chặn. Provider sập thì vẫn trả lời được. Rubric từ 10/16.

## Chặng 2: Project cho CV

| Thứ tự | Project | Dùng lại kiến thức của ngày |
|---|---|---|
| 1 | [ML Platform](projects/01-ml-platform.md) | 1 đến 7 |
| 2 | [Trợ lý tài liệu database](projects/02-knowledge-assistant.md) | 8 đến 14 |
| 3 | [Support Copilot](projects/03-support-copilot.md) | Tất cả |

Đây là bộ mặc định. [Danh sách gợi ý](projects/ideas.md) có thêm năm đề đáng làm và bộ ba project khuyên dùng cho vị trí LLMOps.

Khung gốc trải nội dung này trong 24 tuần, khoảng 240 giờ. 15 ngày đủ để chạm và thực hành từng chủ đề, còn thành thạo đến từ các project. Kubernetes và feature store để sau, đúng như khung gốc khuyên. Bản gốc nằm trong [docs/reference](docs/reference/MLOps-LLMOps-Roadmap-2026.md).
