"""Chấm retrieval trên golden set. Thoát với mã 1 nếu dưới ngưỡng, để CI chặn được."""

import argparse
import json
import sys
from pathlib import Path

from assistant.retrieval import BM25, load_chunks

# Ngưỡng của baseline BM25. Khi retrieval tốt lên thì nâng số này, đừng bao giờ hạ để CI xanh.
MIN_HIT_RATE = 0.85


def load_golden(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def first_hit_rank(retrieved: list[str], relevant: list[str]) -> int | None:
    """Thứ hạng (từ 1) của đoạn đúng đầu tiên, hoặc None nếu không tìm thấy."""
    return next((rank for rank, id in enumerate(retrieved, 1) if id in relevant), None)


def evaluate(index: BM25, golden: list[dict], k: int) -> dict:
    # Câu ngoài tài liệu không có đoạn đúng. Chúng dùng để chấm câu trả lời, không chấm retrieval.
    cases = [case for case in golden if case["relevant"]]
    ranks, misses = [], []
    for case in cases:
        retrieved = [chunk.id for chunk, _ in index.search(case["question"], k)]
        rank = first_hit_rank(retrieved, case["relevant"])
        ranks.append(rank)
        if rank is None:
            misses.append({**case, "retrieved": retrieved})
    hits = [rank for rank in ranks if rank]
    return {
        "cases": len(cases),
        "hit_rate": len(hits) / len(cases),
        "mrr": sum(1 / rank for rank in hits) / len(cases),
        "misses": misses,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kb", type=Path, default=Path("data/kb"))
    parser.add_argument("--golden", type=Path, default=Path("data/golden/v1.jsonl"))
    parser.add_argument("-k", type=int, default=3)
    parser.add_argument("--min-hit-rate", type=float, default=MIN_HIT_RATE)
    args = parser.parse_args()

    result = evaluate(BM25(load_chunks(args.kb)), load_golden(args.golden), args.k)
    print(f"Số câu:        {result['cases']}")
    print(f"Hit rate @{args.k}:   {result['hit_rate']:.3f} (ngưỡng {args.min_hit_rate})")
    print(f"MRR @{args.k}:        {result['mrr']:.3f}")
    for miss in result["misses"]:
        print(f"  Trượt {miss['id']}: {miss['question']}")
        print(f"    cần {', '.join(miss['relevant'])}; tìm được {', '.join(miss['retrieved'])}")
    if result["hit_rate"] < args.min_hit_rate:
        sys.exit("Eval gate: KHÔNG ĐẠT")
    print("Eval gate: ĐẠT")


if __name__ == "__main__":
    main()
