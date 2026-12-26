# Eval Report: Internal Knowledge Assistant v1

- **Ngày:** ...
- **Commit:** ...
- **Prompt version:** v1.3
- **Model:** ...
- **Dataset:** 100 câu hỏi, 3 domain, có reference answer + contexts.

## 1. Kết quả tổng quan
| Metric | Baseline | v1.3 | Ngưỡng | Đạt? |
|---|---|---|---|---|
| Hit rate @5 | 0.72 | 0.86 | ≥ 0.85 | ✅ |
| MRR | 0.61 | 0.74 | ≥ 0.70 | ✅ |
| Faithfulness | 0.78 | 0.88 | ≥ 0.85 | ✅ |
| Answer relevancy | 0.81 | 0.87 | ≥ 0.85 | ✅ |
| Context precision | 0.65 | 0.79 | ≥ 0.75 | ✅ |
| Context recall | 0.70 | 0.84 | ≥ 0.80 | ✅ |
| p95 latency | 2.1s | 1.4s | ≤ 1.5s | ✅ |
| Cost/request | $0.012 | $0.009 | ≤ $0.01 | ✅ |

## 2. Phân tích lỗi
| Nhóm lỗi | Số lượng | Ví dụ | Nguyên nhân |
|---|---|---|---|
| Retrieval miss | 8 | Câu hỏi về chính sách hoàn tiền | Chunk quá lớn |
| Không có citation | 3 | ... | Prompt thiếu instruction |
| Trả lời quá dài | 2 | ... | Không giới hạn token |
| Hallucination | 1 | ... | Context rỗng |

## 3. Thay đổi so với baseline
- Thêm hybrid search (BM25 + vector).
- Thêm reranker.
- Giảm chunk size từ 1000 → 600 token.
- Thêm instruction “chỉ trả lời dựa trên context, nếu không có thì nói không biết”.

## 4. Regression tests mới
- 8 câu retrieval miss → thêm vào golden set.
- 1 hallucination → thêm test case.

## 5. Quyết định
- **Release:** Có, nếu CI eval gate pass và canary 10% không giảm feedback.
- **Rollback:** Prompt v1.2 nếu faithfulness < 0.85 trong 24h.
- **Việc tiếp theo:** cải thiện chunking cho tài liệu pháp lý; thêm semantic cache.

## 6. Chi phí
- Eval 100 câu: $0.40.
- Chạy CI mỗi PR: ~$0.10.
- Budget tháng: $50; alert ở 80%.
