# Lab: LLM Assistant

Trả lời câu hỏi về chính sách của Peach Shop, một cửa hàng giả lập. Mọi chính sách trong `data/kb` đều được viết ra để học.

## Hiện có

| Đường dẫn | Việc |
|---|---|
| `data/kb/` | 8 tài liệu, 24 đoạn |
| `data/golden/v1.jsonl` | 33 câu hỏi có đáp án mẫu và đoạn đúng, trong đó 3 câu ngoài tài liệu |
| `src/assistant/retrieval.py` | Cắt đoạn và tìm kiếm BM25 |
| `src/assistant/evaluate.py` | Hit rate, MRR và eval gate |

BM25 đạt hit rate @3 là 0,867 và MRR 0,789. Bốn câu bị trượt đều diễn đạt khác tài liệu, ví dụ hỏi "tiền ship" trong khi tài liệu viết "phí giao hàng". Đó là chỗ tìm kiếm bằng vector có thể giúp.

```bash
uv run python -m assistant.evaluate -k 5
```

## Chưa có

Sinh câu trả lời, vector, tracing, gateway, guardrail, agent. Đó là việc của ngày 8 đến 14. Phần hiện có chạy không cần API key.
