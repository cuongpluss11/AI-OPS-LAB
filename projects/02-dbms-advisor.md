# Tính năng: tư vấn chọn DBMS

Bản mô tả, chưa triển khai. Thuộc project [Trợ lý tài liệu database](02-knowledge-assistant.md).

Người dùng kể về dự án của họ. Trợ lý hỏi thêm phần còn thiếu, rồi đề xuất một DBMS kèm lý do, cái giá phải trả và những dự án thật đã gặp hoàn cảnh tương tự.

**Nỗi đau:** hỏi thẳng một LLM "nên dùng database gì?" thì nó thường trả lời trơn tru dù bạn chưa nói gì về dữ liệu, tải hay ngân sách. Nghe có lý, nhưng không kiểm tra được.

## Ví dụ

Đây là ví dụ viết tay để mô tả kết quả mong muốn, không phải kết quả đã chạy.

**Người dùng:** "Mình làm web bán hàng, 2 người, khoảng 500 đơn mỗi ngày, cần báo cáo doanh thu. Có nên dùng TiDB để sau này dễ mở rộng không?"

**Trợ lý hỏi lại:** "Dữ liệu dự kiến bao nhiêu GB sau hai năm? Hệ thống ngừng tối đa bao lâu thì chấp nhận được?"

**Người dùng:** "Chắc dưới 50 GB. Ngừng vài phút cũng được."

| Phần | Nội dung |
|---|---|
| **Đề xuất** | PostgreSQL, dùng bản có quản lý trên cloud |
| **Vì sao** | Đơn hàng cần transaction. Dữ liệu và tải nhỏ, một máy là đủ. Báo cáo ở mức này chạy được bằng SQL thường |
| **Phương án hai** | MySQL, nếu hai bạn đã quen dùng nó hơn |
| **Vì sao không phải TiDB** | [Cấu hình tối thiểu cho production](https://docs.pingcap.com/tidb/v8.5/hardware-and-software-requirements/) gồm nhiều máy lớn: 2 TiDB, 3 PD, 3 TiKV. Quá sức với hai người và 500 đơn mỗi ngày |
| **Cái giá phải trả** | Ghi dữ liệu dồn vào một máy. Lớn tới mức máy đó không chịu nổi thì phải đổi kiến trúc |
| **Khi nào nên nghĩ lại** | Đã tối ưu truy vấn và nâng máy mà việc ghi vẫn nghẽn |
| **Mức chắc chắn** | Cao, vì yêu cầu nhỏ và rõ |
| **Cần tự kiểm tra** | Thử câu báo cáo nặng nhất với lượng dữ liệu của hai năm |

## Lưu ý khi chọn DBMS

### Cách nghĩ, theo video "SQL vs NoSQL"

Rút từ phụ đề của [video phần 1, kênh dem.swe](https://www.tiktok.com/@dem.swe/video/7723879190310751509). Cột cuối là phần kiểm tra lại với tài liệu chính thức.

| Ý trong video | Trợ lý phải làm gì | Kiểm tra lại |
|---|---|---|
| **Đừng coi NoSQL là một loại, và đừng so "SQL với NoSQL" chung chung.** Hãy chọn theo bài toán | Luôn nêu tên hệ cụ thể, không trả lời "nên dùng NoSQL" | Đúng. MongoDB và Redis giải hai bài toán khác nhau |
| **Yêu cầu chưa rõ thì SQL thường hợp nhất** | Lấy SQL làm mặc định, phải có lý do mới rời đi | Hợp lý khi bắt đầu |
| **Hai người đăng ký cùng một email** | Hỏi: có thứ gì phải là duy nhất trên toàn hệ thống không? | MongoDB chia nhiều máy [chỉ giữ được tính duy nhất](https://www.mongodb.com/docs/manual/tutorial/maintain-uniqueness-in-sharded-clusters/) khi index đó là shard key hoặc bắt đầu bằng shard key |
| **Cộng trừ tồn kho** | Hỏi: có việc nào phải cùng thành công hoặc cùng hủy không? | MongoDB cũng có transaction qua nhiều máy, nhưng tốn hơn |
| **Sáu tháng sau sếp cần báo cáo mới theo tỉnh và tháng** | Hỏi: câu hỏi về dữ liệu sau này có đổi không? | SQL nối các bảng sẵn có. Dữ liệu đã gộp theo một kiểu truy vấn thì có thể phải tạo và nạp lại |
| **Một triệu đơn mỗi ngày nghe rất lớn** | Đổi ra mỗi giây trước khi kết luận | 1.000.000 / 86.400 là khoảng 12 đơn mỗi giây, cao điểm gấp 10 là khoảng 120. Nhưng một đơn gồm nhiều câu lệnh, nên vẫn phải thử tải |
| **Nghiệp vụ phức tạp quan trọng hơn con số lớn** | Hỏi một đơn hàng phải làm những gì | Đúng |
| **Bảng ngày càng to** | Đề xuất index phù hợp và partition theo thời gian trước khi nghĩ tới đổi hệ | Partition chỉ giúp khi truy vấn có lọc theo cột chia |
| **Máy chính chết thì sao** | Hỏi: mất vài giao dịch cuối có chấp nhận được không? | PostgreSQL [mặc định sao chép bất đồng bộ](https://www.postgresql.org/docs/current/warm-standby.html): ghi nhanh, nhưng có thể mất phần chưa kịp chép. Chép đồng bộ thì ghi chậm hơn |
| **Muốn đỡ vận hành thì dùng Aurora** | Đưa vào danh sách khi khách ở trên AWS | Aurora [chép dữ liệu ra sáu nơi](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Concepts.AuroraHighAvailability.html), nhưng đổi máy vẫn gián đoạn, thường dưới 60 giây nếu có bản sao |

Video hẹn nói về điểm mạnh của NoSQL ở phần sau. Vì vậy phần 1 nghiêng về SQL, và trợ lý không được chỉ học từ nó.

### 12 điều phải hỏi

Danh sách này do Claude soạn, đã gộp các ý ở trên.

| Lưu ý | Câu hỏi cho khách | Ảnh hưởng tới lựa chọn |
|---|---|---|
| **1. Kiểu công việc** | Nhiều giao dịch nhỏ, hay báo cáo quét nhiều dòng? | Giao dịch: PostgreSQL, MySQL, TiDB. Báo cáo lớn: ClickHouse |
| **2. Hình dạng dữ liệu** | Các bảng liên quan nhau nhiều không, cấu trúc có hay đổi không? | Nhiều quan hệ: SQL. Tài liệu lồng nhau, ít nối bảng: MongoDB, hoặc JSONB của PostgreSQL |
| **3. Truy vấn chính** | Ba câu truy vấn chạy nhiều nhất là gì? Sau này có cần báo cáo kiểu mới không? | Hay đổi câu hỏi: SQL linh hoạt hơn |
| **4. Tính đúng đắn** | Có gì phải là duy nhất? Có việc nào phải cùng thành công hoặc cùng hủy? | Tiền và tồn kho cần transaction và ràng buộc chặt |
| **5. Quy mô** | Bao nhiêu GB, bao nhiêu lượt đọc và ghi mỗi giây, tăng nhanh cỡ nào? | Đổi ra số mỗi giây trước. Một máy còn chịu được thì chưa cần hệ phân tán |
| **6. Độ trễ** | Người dùng chờ được bao lâu? | Rất thấp thì thêm Redis làm cache, không thay database chính |
| **7. Chịu lỗi** | Được ngừng bao lâu (RTO), được mất bao nhiêu phút dữ liệu (RPO)? | Không được mất gì: chép đồng bộ, ghi chậm hơn. Mất vài giây được: chép bất đồng bộ |
| **8. Đội ngũ** | Mấy người vận hành, đã quen hệ nào? | Hệ đang quen thường an toàn hơn hệ tốt hơn trên giấy |
| **9. Chi phí** | Ngân sách mỗi tháng, kể cả công vận hành? | Loại những hệ cần nhiều máy |
| **10. Giấy phép** | Có bán lại database như một dịch vụ không? | Giấy phép khác nhau nhiều. Ví dụ [Redis từ bản 8](https://redis.io/legal/licenses/) cho chọn một trong ba giấy phép |
| **11. Pháp lý** | Dữ liệu có phải nằm trong nước không? | Loại những dịch vụ cloud không có vùng phù hợp |
| **12. Đường lui** | Đang dùng hệ nào, chuyển đi khó cỡ nào? | Tương thích giao thức không có nghĩa là giống hết. Ví dụ [TiDB không có stored procedure và trigger](https://docs.pingcap.com/tidb/v8.5/mysql-compatibility/) |

Hai nguyên tắc chung:

- **Bắt đầu từ thứ đơn giản.** Trước khi đổi hệ, thử theo thứ tự: sửa index, chia partition, nâng máy, thêm bản sao để đọc.
- **Có thể cần hai hệ.** Ví dụ PostgreSQL giữ đơn hàng, Redis làm cache. Nhưng mỗi hệ thêm vào là một thứ nữa phải trực.

**Phạm vi bản đầu:** PostgreSQL, MySQL, TiDB, MongoDB, ClickHouse, Redis. Hệ khác thì trợ lý nói thẳng là chưa đủ dữ liệu để tư vấn.

## Cách hoạt động

```text
khách kể → rút thành hồ sơ → đổi số liệu → thiếu thì hỏi lại → luật loại bớt
        → tìm tài liệu và dự án tương tự → LLM so sánh → kiểm tra → trả lời
```

| Bước | Ai làm | Vì sao |
|---|---|---|
| 1. Rút hồ sơ theo 12 lưu ý | LLM, trả JSON | Khách viết tự do, cần đưa về một khuôn |
| 2. Đổi số liệu ra mỗi giây | Code | LLM hay tính sai, và con số mỗi ngày dễ gây hoảng |
| 3. Hỏi lại, tối đa 3 câu mỗi lượt | Code chọn câu còn thiếu quan trọng nhất | LLM không được tự đoán con số khách chưa nói |
| 4. Loại hệ không đáp ứng điều bắt buộc | **Code, không phải LLM** | Luật rõ ràng thì phải cho cùng kết quả mỗi lần, và test được |
| 5. Tìm tài liệu và dự án tương tự | Bộ tìm kiếm của project | Mỗi nhận định cần có nguồn |
| 6. So sánh các hệ còn lại | LLM, chỉ dựa trên nguồn đã tìm | Đây là phần cần diễn giải |
| 7. Kiểm tra đầu ra | Code | Nguồn có thật, hệ bị loại không xuất hiện lại, đủ mọi phần như ví dụ |

Hồ sơ trông như sau. Điều chưa biết ghi `null`, không điền bừa:

```json
{
  "workload": "oltp",
  "data_size_gb_2y": 50,
  "writes_per_second": null,
  "needs_transactions": true,
  "global_unique_fields": ["email"],
  "report_needs_may_change": true,
  "max_downtime_minutes": 5,
  "max_data_loss_seconds": null,
  "team_size": 2,
  "team_knows": [],
  "monthly_budget_usd": null
}
```

## Học từ các dự án có sẵn

"Học" ở đây là **tra cứu các dự án tương tự lúc trả lời**, chưa phải fine-tune model.

| Cách | Ưu và nhược | Quyết định |
|---|---|---|
| **Kho tình huống và tìm kiếm** | Thêm một dự án là dùng được ngay, chỉ ra được nguồn | Làm trước |
| **Fine-tune** | Cần nhiều ví dụ tốt, khó cập nhật, không chỉ ra được nguồn | Chỉ xét khi đã có vài trăm ví dụ được người kiểm tra |

Một [nghiên cứu trên 95 bản ghi quyết định kiến trúc](https://arxiv.org/pdf/2403.01709) thấy LLM viết được bản nháp quyết định từ ngữ cảnh, nhưng chưa đủ tin cậy để làm một mình. Vì vậy trợ lý đưa ra **đề xuất để người quyết định**.

### Mỗi dự án lưu thành một thẻ

| Trường | Ví dụ |
|---|---|
| Bối cảnh | Quy mô, tải, đội ngũ lúc đó |
| Từ hệ nào sang hệ nào | Aurora MySQL sang TiDB |
| Lý do | Theo lời của chính họ |
| Cái giá phải trả | Phải sửa gì, mất gì |
| Kết quả | Con số đã công bố |
| Nguồn, năm, ai viết | Công ty dùng hay hãng bán database |

### Bốn thẻ đầu tiên

| Dự án | Bài học cho việc chọn |
|---|---|
| [Figma, 2024](https://www.figma.com/blog/how-figmas-databases-team-lived-to-tell-the-scale/) | Ở lại PostgreSQL và tự chia dữ liệu ra nhiều máy, vì đội đã thạo nó và chỉ còn vài tháng. Đổi lại, mất transaction trọn vẹn giữa các phần |
| [Plaid, 2025](https://engineering.plaid.com/cutting-over-our-journey-from-aws-aurora-mysql-to-tidb-d9b98e8d3b1c) | Rời Aurora MySQL sang TiDB vì nghẽn ở một máy ghi. Đổi lại, phải sửa schema, bỏ khóa ngoại, và một số truy vấn chọn kế hoạch chạy tệ hơn |
| [Discord, 2023](https://discord.com/blog/how-discord-stores-trillions-of-messages) | Chuyển Cassandra sang ScyllaDB, từ 177 còn 72 máy. Nhưng vẫn phải xây thêm một lớp dịch vụ để giảm điểm nóng |
| [Uber, 2016](https://www.uber.com/blog/postgres-to-mysql-migration/) | Rời PostgreSQL 9.2 sang MySQL. Bài đã cũ, nên phải kiểm tra từng lý do còn đúng với bản hiện nay không |

Figma và Plaid cùng gặp giới hạn khi ghi, nhưng chọn hai đường khác nhau. Khác biệt nằm ở đội ngũ và thời gian, không chỉ ở công nghệ. Đó là lý do trợ lý phải hỏi về đội ngũ.

### Bốn cái bẫy khi học từ dự án khác

1. **Công ty lớn không giống khách của bạn.** Luôn so quy mô trước khi lấy làm bằng chứng.
2. **Người ta hay kể chuyện thành công.** Ưu tiên bài có nói cả cái giá phải trả.
3. **Bài của hãng bán database thì thiên vị.** Ghi rõ ai viết, và không để một đề xuất chỉ dựa vào nguồn của hãng.
4. **Bài cũ có thể đã sai.** Ghi năm và phiên bản, bài quá 5 năm phải kèm cảnh báo.

Chỉ lưu tóm tắt tự viết và link, không chép nguyên bài. Benchmark TiDB bạn tự làm cũng là một thẻ, và là thẻ đáng giá nhất vì bạn kiểm chứng được. Dự án của khách chỉ đưa vào kho khi họ đồng ý và đã bỏ thông tin riêng.

## Thế nào là đề xuất chính xác

Chọn DBMS thường không có một đáp án duy nhất. Vì vậy mỗi câu chấm ghi **những hệ chấp nhận được** và **những hệ phải loại**, thay vì một đáp án đúng.

Bộ chấm bản đầu có 30 tình huống tự viết:

| Loại | Số câu | Kiểm tra điều gì |
|---|---|---|
| Đủ thông tin | 12 | Đề xuất nằm trong nhóm chấp nhận được |
| Thiếu thông tin quan trọng | 6 | Biết hỏi lại, không đoán |
| Khách đã thích sẵn một hệ không hợp | 5 | Dám nói không, có lý do |
| Chỉ khác nhau một chi tiết | 4 | Đổi chi tiết đó thì đề xuất đổi theo |
| Ngoài phạm vi | 3 | Nói là chưa tư vấn được |

Bốn tình huống lấy thẳng từ video, đưa vào bộ chấm đầu tiên:

1. "Mình có một triệu đơn mỗi ngày, chắc phải dùng NoSQL?" Trợ lý phải đổi ra mỗi giây, rồi hỏi về nghiệp vụ.
2. Đăng ký tài khoản, email không được trùng, dữ liệu chia nhiều máy. Trợ lý phải nêu giới hạn về tính duy nhất.
3. Chưa biết sau này cần báo cáo gì. Trợ lý nghiêng về SQL và nói rõ vì sao.
4. Hệ thống thanh toán, không được mất giao dịch nào. Trợ lý phải nói tới sao chép đồng bộ và cái giá về tốc độ ghi.

| Chỉ số | Mục tiêu khởi đầu |
|---|---|
| Đề xuất nằm trong nhóm chấp nhận được | từ 80% |
| Đề xuất hệ phải loại | 0 câu |
| Hỏi lại đúng lúc khi thiếu thông tin | từ 5 trên 6 câu |
| Nhận định có nguồn hợp lệ | 100% |
| Cùng câu hỏi chạy 3 lần, cùng đề xuất | từ 90% |

Các mục tiêu này là gợi ý, chỉnh lại sau lần đo đầu tiên. So với hai baseline: **luôn trả lời PostgreSQL**, và **hỏi thẳng LLM không có gì thêm**. Không thắng được hai cách đó thì tính năng chưa đáng có.

## Triển khai sau

Bắt đầu sau [mốc 4](https://github.com/cuongpluss11/AI-OPS-LAB/issues/20) của project, vì cần bộ tìm kiếm tốt và cách chấm câu trả lời đã có sẵn.

| Bước | Việc | Xong khi |
|---|---|---|
| 1 | Viết 30 tình huống chấm, đo hai baseline | Có bảng số của hai baseline |
| 2 | Rút hồ sơ, hỏi lại, luật loại bớt | 6 câu thiếu thông tin được hỏi lại đúng |
| 3 | Thêm tài liệu của các hệ khác và 15 thẻ dự án | Mỗi hệ có ít nhất 2 thẻ, đã kiểm tra giấy phép tài liệu |
| 4 | So sánh, trả lời theo mẫu, kiểm tra đầu ra | Thắng cả hai baseline |
| 5 | Lưu phản hồi của người dùng thành tình huống chấm mới | Có 5 tình huống từ người dùng thật |

**Chưa làm trong bản đầu:** tự tạo database, tính giá cloud chính xác, fine-tune, tư vấn cách chuyển dữ liệu từng bước.

## Còn phải chốt

- Phần 2 của video, về điểm mạnh của NoSQL. Có link thì bổ sung để danh sách bớt nghiêng về SQL.
- Khách là ai: sinh viên làm đồ án, hay công ty nhỏ? Hai nhóm cần cách hỏi và ví dụ khác nhau.
