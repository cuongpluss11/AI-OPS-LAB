# Cost Model: Support Copilot

## 1. Đơn vị
- 1 ticket = 1 request.
- 1 ngày = 2,000 ticket.
- 1 tháng = 60,000 ticket.

## 2. Chi phí
| Thành phần | Đơn giá | Số lượng/tháng | Chi phí |
|---|---|---|---|
| LLM input token | $x/1M | ... | ... |
| LLM output token | $y/1M | ... | ... |
| Embedding | $z/1M | ... | ... |
| Vector DB | $... | ... | ... |
| GPU (nếu self-host) | $.../h | ... | ... |
| Observability | $... | ... | ... |
| **Tổng** |  |  | **$...** |

## 3. Cost per ticket
- Trung bình: $...
- P95: $...
- Budget: $.../tháng; alert 80%.

## 4. Tối ưu
- Cache semantic: giảm 20–30% request.
- Route model nhỏ cho câu dễ: giảm 40% cost.
- Rerank chỉ top 20: giảm token.
- Batch embedding: giảm 50% thời gian.

## 5. Tradeoff
- Model rẻ hơn: faithfulness giảm 3%.
- Cache: có thể trả lời cũ; TTL 1h.
