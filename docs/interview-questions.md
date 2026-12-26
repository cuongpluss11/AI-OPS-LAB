# 20 câu hỏi phỏng vấn

Trả lời thành tiếng trong 2 phút mỗi câu, lấy ví dụ từ chính repo này. Câu nào không có ví dụ thì đó là phần cần làm thêm.

## MLOps

1. MLOps và LLMOps khác nhau ở artifact và failure mode nào?
2. Vì sao phải version data, không chỉ version code/model?
3. Training-serving skew là gì, phát hiện thế nào?
4. Batch và online serving: chọn khi nào, tradeoff?
5. Canary và blue-green: khác gì, khi nào dùng?
6. Rollback một model cần những gì (artifact, config, traffic, database)?
7. SLO và error budget là gì? Cho ví dụ cho một API dự đoán.
8. Data drift và concept drift khác gì? Không có label thì monitor thế nào?
9. Thiết kế alert drift thế nào để ít false positive mà vẫn bắt được sự cố?

## LLMOps

10. RAG eval: retrieval metrics và answer metrics khác gì?
11. Làm sao biết câu trả lời sai do retrieval hay do model/prompt?
12. LLM-as-judge có rủi ro gì? Giảm thiểu thế nào?
13. Golden set nên có bao nhiêu case? Cập nhật khi nào?
14. Prompt versioning và eval gate trong CI hoạt động thế nào?
15. Một trace LLM request gồm những span/attribute nào?
16. Cost per request tính thế nào? Giảm 50% mà không giảm quality bằng cách nào?
17. Prompt injection trực tiếp và gián tiếp khác gì? Phòng thủ ra sao?
18. Excessive agency là gì? Thiết kế tool permission cho agent thế nào?
19. Provider outage: fallback, timeout, retry, circuit breaker nên đặt thế nào?
20. Trong 5 phút đầu của một sự cố production, bạn kiểm tra gì và làm gì?
