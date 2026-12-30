# Lý thuyết Ngày 4: Thí nghiệm, registry, dữ liệu

Phần 2: MLOps · Đọc xong thì làm [trắc nghiệm trên web](README.md#trắc-nghiệm-và-thực-hành-trên-web) · Khoảng 1 giờ, theo ước lượng

Hôm nay xoay quanh một câu hỏi: **ai đó hỏi "con số 3,52 này ở đâu ra?", bạn có dựng lại được không?** Không dựng lại được thì con số đó chỉ là lời kể.

## 1. Vì sao lưu code thôi chưa đủ

Một model là kết quả của bốn thứ:

```text
code + dữ liệu + tham số + môi trường → model → con số
```

Git chỉ giữ thứ đầu tiên. Đổi bất kỳ thứ nào trong ba thứ còn lại, model cũng khác. **Truy vết (lineage)** nghĩa là từ một model đang chạy, lần ngược ra được đủ bốn thứ.

| Thứ | Ghi lại bằng |
| --- | --- |
| Code | Commit SHA |
| Dữ liệu | Danh sách tháng, và mã băm của file |
| Tham số | MLflow |
| Môi trường | `uv.lock`, nằm trong commit |

Lab cố định `random_state=42`. Mình train hai lần trên cùng máy, cùng dữ liệu thì hai model cho dự đoán giống hệt nhau. Nếu của bạn lệch, nghĩa là một trong bốn thứ trên đã đổi.

## 2. Experiment tracking

Không ghi lại, sau 20 lần thử bạn chỉ nhớ "có lần ra 3,4 gì đó". MLflow là cuốn sổ thí nghiệm tự ghi:

| Từ | Nghĩa |
| --- | --- |
| **Experiment** | Một câu hỏi, ví dụ "dự báo taxi" |
| **Run** | Một lần thử, có tham số, metric và file đi kèm |
| **Artifact** | File sinh ra: model, biểu đồ |

### So sánh thế nào mới công bằng

- **Cùng tập test.** Khác tập test thì hai con số không so được với nhau.
- **Mỗi lần chỉ đổi một thứ.** Đổi hai thứ mà tốt lên thì không biết nhờ cái nào.
- **Đừng thử mãi trên một tập test.** Thử 200 cấu hình rồi chọn cái cao nhất thì một phần là do may. Đúng ra phải có ba phần: train, validation để chọn cấu hình, test chỉ dùng một lần ở cuối. Lab bỏ qua phần validation cho gọn, và bạn nên biết đó là một điểm yếu.

Số đo thử trên lab:

| Cấu hình | MAE |
| --- | --- |
| Baseline "tuần trước" | 4,19 |
| `max_leaf_nodes=7`, model đơn giản hơn | 3,76 |
| Mặc định | 3,52 |
| `max_iter=300, learning_rate=0.05`, học chậm và lâu hơn | 3,46 |

Từ 3,52 xuống 3,46 là tốt hơn 2%. Có đáng không? Phải hỏi thêm: chênh lệch này có lặp lại ở tuần khác không, và train lâu hơn thì tốn gì?

## 3. Model registry: danh bạ của các model

Tracking ghi **mọi lần thử**. Registry chỉ giữ những model **đủ tốt để dùng**, đánh số phiên bản 1, 2, 3.

**Alias** là cái tên trỏ vào một phiên bản. API không hỏi "cho tôi bản 7" mà hỏi "cho tôi bản đang là `champion`", viết là `models:/demand@champion`.

```text
champion ──→ version 7
             version 8   (kém hơn, vẫn nằm trong kho)
```

Đổi model tức là dời con trỏ. Code không đổi, image không đổi. Rollback cũng chỉ là dời con trỏ về. Đây chính là ý tưởng của revision ở Ngày 3, áp dụng cho model. Tài liệu cũ hay nói tới *stage* như Staging, Production. Chúng đã [bị khai tử](https://mlflow.org/docs/latest/ml/model-registry/workflow/), hãy dùng alias.

**Chỗ dễ nhầm:** API nạp model lúc khởi động, nên dời alias xong API **chưa đổi ngay**. Phải khởi động lại, hoặc cho API định kỳ hỏi lại registry.

## 4. Kiểm tra dữ liệu: chặn ở cửa

Code hỏng thì báo lỗi. Dữ liệu hỏng thì thường **im lặng**: model vẫn train xong, vẫn ra con số, chỉ là con số vô nghĩa. Vì vậy phải kiểm tra trước khi train.

| Loại kiểm tra | Ví dụ với dữ liệu taxi |
| --- | --- |
| Cấu trúc | Có đủ hai cột, đúng kiểu ngày giờ |
| Miền giá trị | `zone_id` từ 1 đến 265, số chuyến không âm |
| Đầy đủ | Mỗi khu vực có đủ mọi giờ, không thiếu, không trùng |
| Số lượng | Không ít bất thường so với tháng trước |

Pandera cho bạn viết các luật này thành một **schema**, chạy qua là biết dòng nào sai. Đặt schema ở **ranh giới**: lúc dữ liệu vừa vào, và ngay trước khi train.

Mức độ phản ứng cũng cần nghĩ. Mất một cột thì dừng ngay. Lẫn vài chuyến có ngày năm 2009 thì bỏ các dòng đó và ghi lại số lượng, như `hourly_demand` đang làm.

### Dòng hỏng: bỏ đi, cách ly, hay dừng hẳn

Bỏ dòng hỏng rồi train tiếp nghe hợp lý, cho tới ngày 40% số dòng bị bỏ mà không ai biết. Vì vậy cần thêm một con số: **tỷ lệ dòng hỏng tối đa**.

| Tình huống | Phản ứng |
| --- | --- |
| Vài dòng hỏng, dưới ngưỡng | Chuyển các dòng đó sang folder `quarantine/`, train tiếp, ghi lại số lượng |
| Vượt ngưỡng | Dừng pipeline, báo người, giữ model cũ |
| Mất cột, sai kiểu cả cột | Dừng ngay, không cần tính tỷ lệ |

**Cách ly** tốt hơn xóa, vì sau này còn mở ra xem được nguồn nào gửi dữ liệu bẩn.

Còn một loại lỗi mà kiểm tra từng cột không thấy: hai bảng không khớp nhau. Mỗi bảng đều đúng kiểu, nhưng bảng chuyến xe có `zone_id` không tồn tại trong bảng khu vực. Kiểm tra này gọi là **toàn vẹn tham chiếu** (referential integrity).

## 5. Data leakage: điểm đẹp giả

Leakage là khi lúc train, model được thấy thứ mà lúc chạy thật **chưa có**. Hai kiểu hay gặp:

- **Chia ngẫu nhiên dữ liệu có thời gian.** Model học ngày 20 rồi bị hỏi ngày 19. Trong thực tế không ai được xem trước tương lai.
- **Feature biết trước đáp án.** Dự báo trước 24 giờ mà dùng số chuyến của một giờ trước là gian lận, dù vô tình.

Câu hỏi để tự kiểm tra: *đúng lúc cần dự đoán, tôi đã có con số này trong tay chưa?* Kết quả đẹp bất ngờ thì nghi leakage trước khi mừng.

## 6. DVC trong một phút

Git không hợp với file lớn. DVC để dữ liệu ở kho riêng, chỉ commit một file nhỏ ghi **mã băm** của nó. Checkout commit cũ rồi `dvc checkout` là có đúng dữ liệu cũ. `dvc repro` chạy lại chuỗi bước, và bỏ qua bước nào có đầu vào không đổi.

## 7. Công nghệ trong bài

### MLflow: bên trong có gì

| Phần | Giữ gì |
| --- | --- |
| **Tracking server** | Giao diện và API nhận số liệu |
| **Backend store** | Tham số, metric, danh sách phiên bản. Là một database, mặc định SQLite |
| **Artifact store** | File lớn như model, biểu đồ. Là một folder hoặc kho như S3 |

Registry [bắt buộc cần database](https://mlflow.org/docs/latest/self-hosting/architecture/backend-store/). Kiểu lưu bằng file thường mà nhiều bài hướng dẫn cũ dùng đang sắp bị bỏ.

**Signature** là mô tả đầu vào và đầu ra của model, lưu cùng model. Gửi thiếu cột hoặc sai kiểu thì bị chặn lúc gọi, thay vì ra một con số vô nghĩa.

**Bẫy:** MLflow chạy ở máy bạn thì API trên cloud không thấy nó. Muốn cloud nạp model theo alias thì server và kho file phải lên mạng, có đăng nhập. Chưa làm được việc đó thì đóng model vào image là lựa chọn hợp lý.

### Pandera: luật cho bảng dữ liệu

**Chữa nỗi đau:** dữ liệu sai mà train vẫn xong, không có lỗi nào.

Bạn viết luật cho từng cột, rồi cho bảng chạy qua. Hai điều nên biết:

- Mặc định nó dừng ở lỗi đầu tiên. Bật `lazy=True` để thấy **mọi** lỗi trong một lần.
- Viết test cho schema bằng cách đưa vào bảng hỏng đúng một kiểu. Schema chưa từng chặn gì thì chưa đáng tin.

Cùng vai trò có Great Expectations, nhiều chức năng hơn và nặng hơn.

### DVC: khi nào mới cần

| Tình huống | Đủ dùng |
| --- | --- |
| Dữ liệu tải lại được từ một nguồn công khai, không đổi | Ghi mã băm vào MLflow |
| Dữ liệu tự làm, hay sửa, nhiều người dùng | DVC |

Lab taxi thuộc dòng đầu, nên DVC ở đây là để biết, không phải vì thiếu nó thì hỏng.

### Model card: nhãn hướng dẫn sử dụng

Một trang ghi model học từ gì, giỏi việc gì, và quan trọng nhất là **khi nào không nên dùng**. Với lab: chỉ học hai tháng đầu 2020, chỉ 30 khu vực đông nhất, không biết ngày lễ.

## Tự kiểm tra

1. Cùng một commit, hai người train ra hai con số. Kể ba nguyên nhân.
2. Run khác registered model version ở đâu?
3. Dời alias `champion` xong mà API vẫn trả kết quả cũ. Vì sao?
4. Vì sao kiểm tra dữ liệu phải đứng trước bước train?
5. MAE tự nhiên giảm từ 3,5 xuống 0,4. Việc đầu tiên bạn làm là gì?
6. Vì sao nên cách ly dòng hỏng thay vì xóa, và vì sao vẫn cần một ngưỡng?

<details>
<summary>Đáp án</summary>

1. Dữ liệu khác, tham số khác, phiên bản thư viện khác, hoặc không cố định seed.
2. Run là một lần thử bất kỳ. Version là model đã được chọn đưa vào kho để dùng.
3. API đã nạp model vào bộ nhớ lúc khởi động. Cần khởi động lại hoặc cho nó nạp lại.
4. Dữ liệu hỏng không làm train báo lỗi, nó chỉ tạo ra model sai một cách im lặng.
5. Tìm leakage: xem feature nào mới thêm, và cách chia tập test.
6. Cách ly để còn tìm được nguyên nhân. Có ngưỡng để không train trên phần dữ liệu ít ỏi còn sót lại mà tưởng mọi thứ ổn.

</details>

---

[Ngày 4](README.md) · [Tiếp: trắc nghiệm trên web →](README.md#trắc-nghiệm-và-thực-hành-trên-web)
