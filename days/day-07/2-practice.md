# Thực hành Ngày 7: Mọi biểu đồ đều xanh, còn model thì đã hỏng

Phần 2: MLOps · Project: [Dự báo nhu cầu taxi](../../labs/ml-platform/README.md) · Khoảng 3 đến 4 giờ, theo ước lượng · Làm sau [lý thuyết](1-theory.md) và [trắc nghiệm](README.md#trắc-nghiệm-và-thực-hành-trên-web)

**Nỗi đau:** Tháng 4/2020, New York phong tỏa. API dự báo taxi vẫn trả 200, vẫn nhanh, không một dòng lỗi. Nhưng con số dự báo đã sai từ nhiều tuần trước.

Ghi mọi con số vào `notes/pains.md` của project, mỗi ngày một mục. Đây là chất liệu để đi phỏng vấn.

## 1. Làm cách dễ nhất

Chạy API với model train từ tháng 1 và 2/2020. Nhờ AI viết script phát lại dữ liệu tháng 4/2020 vào `/predict`, và lưu cả dự đoán lẫn số chuyến thật. Mở dashboard hoặc `/metrics` của Ngày 1.

## 2. Để nó đau

1. Chỉ nhìn tỷ lệ lỗi và độ trễ, nói xem hệ thống có vấn đề không.
2. Tính MAE của model trên tháng 4. So với 3,52 hồi tháng 2, bạn kết luận gì?
3. Tính thêm MAE của cách đoán "giống giờ này tuần trước". Kết luận có đổi không?

<details>
<summary>Đáp án, xem sau khi đã tự trả lời</summary>

MAE của model là 1,52, nhỏ hơn hồi tháng 2, nên rất dễ tưởng nó giỏi lên. Thật ra số chuyến giảm hơn mười lần nên sai số cũng nhỏ theo. Baseline chỉ sai 0,78, tức là model thua cả cách đoán đơn giản nhất.

</details>

## 3. Chữa

Tự tính PSI cho `lag_24h` một lần, theo công thức trong bài lý thuyết. Rồi giao:

> Viết `demand/drift.py` so feature của một tháng với tập train, giữ đúng 30 khu vực lúc train, tính PSI và đưa ra metric. Khi có số chuyến thật thì tính MAE của model, MAE của baseline và tỷ lệ giữa hai số. Đặt cảnh báo khi PSI trên 0,25, khi model thua baseline, và khi job này không chạy trong 26 giờ. Cảnh báo gọi pipeline train lại của Ngày 5, vẫn phải qua gate. Đang deploy hoặc pipeline đang chạy thì không gọi thêm, chỉ ghi log lý do.

## 4. Phá lại

Chạy với tháng 2 trước: phải im lặng. Rồi chạy với tháng 4.

| | Trước | Sau |
|---|---|---|
| Biết model hỏng nhờ đâu | | |
| Thời gian tới lúc biết | | |
| Tháng 2 có báo nhầm không | | |
| Model sau khi train lại có thắng baseline không | | |
| Cảnh báo kêu hai lần liền, có mấy pipeline chạy | | |

Cú cuối: cho cột `lag_24h` thành toàn số 0. Hệ thống có tự train lại bằng rác không?

## Rút ra

**Giải thích được:** vì sao không đặt cảnh báo trên MAE đứng một mình?

**Thứ nó thay thế:** chờ người dùng than phiền.

## Đi xa hơn

- Cho cảnh báo kêu trong lúc đang canary của Ngày 6. Hệ thống phải dừng canary và không train lại.
- Đọc [hệ thống gợi ý sách trên AWS](../../docs/case-study-sagemaker.md), rồi so từng mảnh với thứ bạn vừa tự làm.
- Tắt job drift. Biểu đồ đứng yên trông rất đẹp. Cảnh báo "job không chạy" có kêu không?
- Vẽ lại từ đầu tới cuối đường đi của dữ liệu trong Ngày 4 đến 7, trên giấy trắng.

## Hay kẹt

| Thấy | Thường là do |
|---|---|
| PSI cao ngay cả với tháng 2 | Chia cột lại cho từng tháng, thay vì dùng cột của tập train |
| Danh sách khu vực khác lúc train | Đang chọn lại 30 khu vực đông nhất của tháng mới |

---

[← Lý thuyết](1-theory.md) · [Ngày 7](README.md) · [Ngày 8 →](../day-08/README.md)
