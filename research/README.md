# Lộ trình đọc hiểu: agent biết hỏi trước khi tối ưu

Những thứ cần nắm để hiểu hai bài báo dưới đây và bắt đầu đề tài từ chúng.

| Gọi tắt | Bài báo | Đóng góp chính |
|---|---|---|
| **OR-Clarify** | [Ask Before You Optimize](https://arxiv.org/abs/2609.05258) (09/2026) | Benchmark 100 ca bị giấu yêu cầu, và InterOPT, phương pháp hỏi hai bước. Có [code](https://github.com/AIOR-Research/InterOpt) và [dữ liệu](https://huggingface.co/datasets/AIOR-Research/OR-Clarify). |
| **Ask2Decide** | [From Questions to Decisions](https://arxiv.org/abs/2611.13015) (11/2026) | Benchmark 43 bài lập kế hoạch, dùng solver tính giá trị của từng thông tin bị giấu. Tác giả ghi là còn đang làm. Bài không kèm link code, tìm ngày 26/12/2026 cũng chưa thấy. |

## Ý chính của hai bài

Người dùng nhờ LLM lập kế hoạch nhưng thường nói thiếu. Cả hai bài hỏi: **agent có biết mình đang thiếu gì và hỏi đúng thứ đó không?** Khác nhau ở cách định nghĩa "đúng thứ":

| | OR-Clarify | Ask2Decide |
|---|---|---|
| Thông tin bị giấu | Mục tiêu, ràng buộc, giả định của mô hình | Sự kiện hôm nay và quy tắc không ghi trong hồ sơ |
| Thế nào là quan trọng | Làm **cấu trúc mô hình** thay đổi | Làm **kế hoạch tốt nhất** thay đổi |
| Ai xác định | Nhãn P0, P1, P2, có người kiểm tra | Solver tính regret ∆ |
| Chấm cái gì | Agent hỏi trúng bao nhiêu mục, dừng đúng lúc không | Kế hoạch **đầu tiên** tốt đến đâu |
| Người dùng giả lập | LLM chỉ trả lời đúng điều được hỏi | CalOp, chỉnh theo 79 phiên với 19 người thật |
| Có đề xuất cách hỏi không | Có, InterOPT | Không, chỉ gợi ý hướng "hỏi theo regret" |

Chỗ hở nằm ở hàng cuối: một bài có cách hỏi nhưng không đo giá trị của câu hỏi, bài kia đo được giá trị nhưng chưa có cách hỏi.

## Thứ tự học

Bước nào trả lời được phần **Tự kiểm tra** thì bỏ qua. Một buổi khoảng 2 giờ, số buổi là ước lượng.

| Bước | Nội dung | Buổi | Cần cho |
|---|---|---|---|
| 1 | Đọc lướt hai bài | 1 | Cả hai |
| 2 | Mô hình tối ưu LP, MILP và solver | 3 | Cả hai |
| 3 | Giá trị thông tin và regret | 2 | Ask2Decide, mục 2.2 |
| 4 | Agent hỏi lại và người dùng giả lập | 2 | Cả hai |
| 5 | Đánh giá và thống kê | 1 | Phần thí nghiệm |
| 6 | Đọc kỹ và chạy thử code | 3 | Cả hai |
| 7 | Chốt câu hỏi nghiên cứu | 1 | Đề tài |

Nếu đang theo [roadmap 15 ngày](../ROADMAP.md): [ngày 9](../days/day-09/README.md) (LLM judge) bổ trợ cho bước 5, [ngày 13](../days/day-13/README.md) (vòng lặp agent, tool) bổ trợ cho bước 4. Hai bài này không cần Docker, Terraform, RAG hay fine-tune.

### Bước 1: Đọc lướt

Mỗi bài chỉ đọc abstract, introduction, các hình và kết luận. Bỏ qua công thức. Ghi lại từ nào chưa hiểu.

**Tự kiểm tra**
- [ ] Kể lại ví dụ xe đưa đón ở Hình 1 của Ask2Decide: vì sao hỏi giờ về của xe 1 thì có ích, còn xe 2 thì không?
- [ ] "Premature formulation" trong OR-Clarify là lỗi gì?

### Bước 2: Mô hình tối ưu và solver

Đây là nền quan trọng nhất. Cần nắm:

- Biến quyết định, hàm mục tiêu, ràng buộc, miền khả thi.
- Khả thi (feasible) khác tối ưu (optimal). Optimality gap là gì.
- LP khác MILP ở đâu, biến nhị phân dùng để làm gì.
- Ràng buộc cứng và ràng buộc mềm (có phạt).
- Đọc hiểu đề của vài bài kinh điển: vận tải, phân công, định tuyến xe có khung giờ, job shop.
- Solver trả về gì: trạng thái, nghiệm, cận (bound).

**Học từ**
- [MIT 15.053](https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/): bài 2 (lập mô hình), 10, 11 và 14 (quy hoạch nguyên). Bài 12 (branch and bound) đọc để hiểu cận.
- [PuLP: bài toán pha trộn](https://www.coin-or.org/PuLP/CaseStudies/a_blending_problem.html): làm theo từng bước bằng Python. Nên cài `pulp<3`, vì PuLP 4 đã đổi cách tạo biến nên code trong hướng dẫn cũ sẽ lỗi.

Chưa cần: chứng minh simplex, đối ngẫu, cutting planes. Chưa cần Gurobi, CBC đi kèm PuLP 2 là đủ để học.

**Tự kiểm tra**
- [ ] Tự viết một bài vận tải 2 kho, 3 cửa hàng bằng PuLP và giải ra nghiệm.
- [ ] Thêm một ràng buộc làm bài toán vô nghiệm, đọc đúng trạng thái solver trả về.
- [ ] "Nhu cầu là 1.000 sản phẩm" có thể thành những ràng buộc khác nhau nào? Đây là ví dụ trong mục 4.1 của OR-Clarify.

### Bước 3: Giá trị thông tin và regret

Phần khó nhất của Ask2Decide. Cần nắm:

- **Giá trị thông tin:** biết thêm một điều chỉ có giá khi nó làm ta quyết định khác đi.
- **Minimax regret:** chọn phương án mà trong trường hợp xấu nhất vẫn thiệt ít nhất.
- **Standalone và conditional regret:** giá trị của một thông tin khi chưa biết gì khác, và khi đã biết hết những thứ còn lại.
- **Information gain khác regret:** câu trả lời có thể cho nhiều thông tin mà kế hoạch vẫn giữ nguyên.

**Học từ**
- [MIT 15.053](https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/): bài 18 (cây quyết định) và 19 (giá trị thông tin).
- [Algorithms for Decision Making](https://algorithmsbook.com): chương 6, phần value of information.
- [Learning to Ask Good Questions](https://aclanthology.org/P18-1255/): dùng giá trị thông tin để xếp hạng câu hỏi làm rõ.

**Bài tập: tính ∆ bằng tay**

Cần chở 10 tấn hàng, chia được tùy ý. Hồ sơ ghi: xe A giá 4 mỗi tấn, xe B giá 5 mỗi tấn, mỗi xe chở tối đa 10 tấn. Kế hoạch tốt nhất theo hồ sơ là A chở hết, chi phí 40. Hôm nay có thể có một trong các sự kiện sau, xét riêng từng cái. Tính regret trước khi mở đáp án.

1. Xe A chỉ chở được 6 tấn.
2. Xe B chỉ chở được 6 tấn.
3. Giá xe A là 4,5.
4. Giá xe A là 6.

<details>
<summary>Đáp án</summary>

| Sự kiện | Chi phí tối ưu mới | Regret ∆ | Ý nghĩa |
|---|---|---|---|
| 1. A chở tối đa 6 | 44 | 0,10 | Đáng hỏi. |
| 2. B chở tối đa 6 | 40 | 0 | "Twin" của số 1: nghe giống hệt nhưng không đổi kế hoạch. |
| 3. Giá A là 4,5 | 45 | 0 | Chi phí tăng, nhưng A chở hết vẫn là tốt nhất. |
| 4. Giá A là 6 | 50 | 0,111 | Phương án an toàn nhất: A chở 5,56 tấn, B chở 4,44 tấn. |

Số 3 cho thấy vì sao không thể chỉ so hai chi phí tối ưu. Số 4 cũng vậy: so chi phí thì ra 0,25, còn regret đúng theo công thức (3) là 0,111. Công thức tắt (5) trong bài chỉ dùng được khi sự kiện không đổi hàm mục tiêu và chỉ bớt, hoặc chỉ thêm, phương án khả thi.

</details>

**Tự kiểm tra**
- [ ] Viết hàm `regret(theta_0, theta_1)` bằng PuLP, ra đúng bốn số trên.
- [ ] Giải thích công thức (2), (3), (4) trong Ask2Decide bằng lời của mình.
- [ ] Trong Hình 1, vì sao H2 có ∆ riêng lẻ 0,353 nhưng ∆ có điều kiện chỉ 0,007?

### Bước 4: Agent hỏi lại và người dùng giả lập

Cần nắm:

- Vòng lặp agent: đọc ngữ cảnh, chọn hỏi, gọi tool hoặc dừng.
- Ba quyết định khi làm rõ: có cần hỏi không, hỏi gì, khi nào dừng.
- Silent assumption: tự điền giả định mà không nói ra.
- Vì sao người dùng do LLM đóng làm sai lệch kết quả: trả lời quá đầy đủ, quá hợp tác.

**Đọc theo thứ tự**
1. [τ-bench](https://arxiv.org/abs/2406.12045): khung agent, tool và người dùng giả lập.
2. [QuestBench](https://arxiv.org/abs/2503.22674): chọn đúng câu hỏi còn thiếu.
3. [GATE](https://arxiv.org/abs/2310.11589): để LLM tự hỏi nhằm hiểu ý người dùng, là một baseline trong OR-Clarify.
4. [Lost in Simulation](https://arxiv.org/abs/2601.17087): người dùng giả lập khác người thật ra sao.
5. [OptiMUS](https://arxiv.org/abs/2402.10172): LLM viết mô hình tối ưu khi đề **đầy đủ**, để thấy hai bài này thêm gì.

Mỗi bài chỉ cần abstract, hình chính và phần cách đánh giá.

**Tự kiểm tra**
- [ ] Vì sao Ask2Decide chấm kế hoạch đầu tiên, không chấm kế hoạch cuối?
- [ ] Sau một kế hoạch sai, người thật giấu lý do trong 43% câu trả lời, LLM mặc định chỉ 7%. Điều đó làm điểm của agent lệch thế nào?

### Bước 5: Đánh giá và thống kê

Cần nắm:

- LLM judge và cách kiểm tra judge bằng người chấm.
- Lấy trung bình trong từng ca trước, rồi mới giữa các ca. Đơn vị thống kê là ca, không phải lượt chạy.
- Bootstrap 95% theo ca.
- Ablation: bỏ từng phần để xem phần đó đóng góp gì.
- Nhóm đối chứng: twin trong Ask2Decide, và điều kiện biết đủ thông tin (all-info).

**Học từ:** [Judging LLM-as-a-Judge](https://arxiv.org/abs/2306.05685), rồi [How to Correctly Report LLM-as-a-Judge Evaluations](https://arxiv.org/abs/2511.21140).

**Tự kiểm tra**
- [ ] Phân biệt Core Exact, All-Slot Exact và Silent/run.
- [ ] Giải thích asking gap. Vì sao gap nhỏ chưa chắc là agent hỏi giỏi?
- [ ] Tự viết bootstrap theo ca bằng NumPy, khoảng 10 dòng.

### Bước 6: Đọc kỹ và chạy thử

**OR-Clarify:** đọc mục 3, 4, 5 rồi 6. Tập trung vào Algorithm 1 và Bảng 2, 3.

- [ ] Mở `data/orclarify_001.toml` trong [repo InterOpt](https://github.com/AIOR-Research/InterOpt), tìm phần agent được thấy và phần bị giấu.
- [ ] Chạy một ca theo Quick start của repo. Cần API key và có tốn phí. Chạy đủ là 100 ca, mỗi ca 5 lần, nên đừng bắt đầu từ đó.
- [ ] Đọc `transcript.md`, tự chấm agent hỏi trúng mục nào, rồi so với `judge_result.json`.

**Ask2Decide:** đọc mục 2, 3, 5 rồi 4. Phụ lục B giải thích cách tính regret.

- [ ] Chọn một bài toán nhỏ, tự viết 2 thông tin bị giấu và 2 twin, tính ∆ bằng hàm ở bước 3.

**Những kết quả nên nhớ, kèm giới hạn**

| Kết quả | Giới hạn |
|---|---|
| InterOPT đạt Core Exact 0,675 so với 0,506 của MC-D khi hỏi dạng trắc nghiệm. | Hỏi khoảng 10 câu so với 2,4 câu. Ở dạng hỏi mở thì ORPilot (0,583) và GATE (0,560) cao hơn InterOPT (0,538). |
| Ở dạng hỏi mở, 40,6% lượt chạy của InterOPT dừng quá sớm. | Do LLM judge gán nhãn. |
| Kế hoạch đầu tiên không khả thi ở 58% đến 98% bài khi thiếu thông tin. | 4 model, 1 seed, người dùng là CalOp. |
| Model hỏi ra thông tin quan trọng chỉ nhỉnh hơn twin một chút (39% đến 52% so với 32% đến 41%). | Tính trên ba model có hỏi thường xuyên. |

### Bước 7: Chốt câu hỏi nghiên cứu

Hướng nối thẳng hai bài: **agent dùng solver để ước lượng regret của từng điều còn thiếu, hỏi điều có regret cao nhất, và dừng khi mọi regret đều nhỏ.** Ask2Decide nêu "regret-guided asker" như một baseline nên có, nhưng chưa làm.

Phần khó, cũng là phần có thể đóng góp:

- Benchmark tính ∆ khi đã biết đáp án. Agent thì không, nên phải tự đoán những giá trị có thể xảy ra.
- Muốn tính regret phải có mô hình trước, mà mô hình lại đang thiếu thông tin.
- Một điều có thể vô hại khi đứng riêng nhưng quan trọng khi đi cùng điều khác, như S1 trong Hình 1.
- Mỗi câu hỏi có giá: người dùng mất thời gian và có thể bỏ cuộc.

Các hướng khác:

| Hướng | Điểm xuất phát |
|---|---|
| Biết khi nào nên dừng | Lỗi chính của InterOPT ở dạng hỏi mở |
| Gắn ∆ cho OR-Clarify, xem nhãn P0, P1, P2 có khớp với regret không | Dữ liệu đã công bố, nhưng phải tự viết mô hình tham chiếu |
| Người dùng giả lập giống người Việt | Cách làm CalOp, cần thu phiên với người thật |

**Đọc trước khi chốt, vì gần với đề tài**

| Bài | Đã làm gì | Khác ở đâu |
|---|---|---|
| [CLEAT](https://arxiv.org/abs/2610.12655) | Huấn luyện agent hỏi theo giá trị câu hỏi | Cần train, ước lượng bằng rollout, không dùng solver |
| [One More Turn, Less Regret](https://arxiv.org/abs/2607.21143) | Benchmark chấm cách hỏi bằng regret | Bài hỏi đáp và tìm sản phẩm. Regret là của cả cách hỏi, không phải của từng thông tin |
| [Clarification with Information Gain](https://arxiv.org/abs/2606.03135) | Thưởng câu hỏi theo lượng thông tin | Đo thông tin, không đo quyết định |
| [The Price of Asking Again](https://arxiv.org/abs/2612.26901) | Lý thuyết: khi nào nên hỏi nếu hỏi thừa làm người dùng khó chịu | Không có thí nghiệm với solver. Hữu ích cho phần giá của câu hỏi |
| [Let's Have a Conversation](https://arxiv.org/abs/2604.02666) | Agent tối ưu lịch vào học qua hội thoại | Không chọn câu hỏi theo giá trị |

Ý "hỏi theo giá trị" nói chung vì vậy không còn mới. Phần có thể mới là tính giá trị bằng solver trong bài toán tối ưu. Đây là kết quả tìm nhanh ngày 26/12/2026, cần tìm kỹ lại trước khi viết đề cương.

**Xong lộ trình khi viết được một trang gồm:**
- [ ] Một câu hỏi nghiên cứu và giả thuyết có thể sai.
- [ ] Baseline, dữ liệu và metric.
- [ ] Khác gì so với năm bài ở bảng trên.
- [ ] Thí nghiệm nhỏ nhất để biết ý tưởng có đáng làm tiếp không.

## Thuật ngữ

| Từ | Nghĩa |
|---|---|
| Brief | Yêu cầu ban đầu agent được thấy |
| Hidden slot, hidden item | Thông tin bị giấu, tên gọi trong OR-Clarify và Ask2Decide |
| Formulation-critical | Đổi giá trị thì đổi cấu trúc mô hình |
| Gap ledger | Sổ ghi những điều còn thiếu của InterOPT, trạng thái Open hoặc Asked. Asked chỉ là đã hỏi, chưa chắc đã rõ |
| θ∅, θH | Bài toán theo hồ sơ, và bài toán thật với mọi thông tin bị giấu |
| ℓ(x; θ) | Mức thiệt của kế hoạch x: 0 là tối ưu, 1 là không khả thi hoặc quá tệ |
| ∆sa, ∆cond | Regret khi chưa biết gì khác, và khi đã biết hết phần còn lại |
| Twin | Thông tin cùng dạng với một thông tin quan trọng nhưng có regret bằng 0 |

## Giấy phép

Dữ liệu OR-Clarify dùng CC BY-NC 4.0, tức là phi thương mại. Repo InterOpt không có file giấy phép ở thư mục gốc (kiểm tra ngày 26/12/2026), nên hỏi tác giả trước khi chép code sang repo khác.
