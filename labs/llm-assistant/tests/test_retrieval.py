import subprocess
import sys
from pathlib import Path

import pytest

from assistant.evaluate import evaluate, first_hit_rank, load_golden
from assistant.retrieval import BM25, Chunk, load_chunks, slugify, tokenize

ROOT = Path(__file__).parents[1]
KB = ROOT / "data/kb"
GOLDEN = ROOT / "data/golden/v1.jsonl"


def run_gate(threshold: str) -> int:
    command = [sys.executable, "-m", "assistant.evaluate", "--min-hit-rate", threshold]
    return subprocess.run(command, cwd=ROOT, capture_output=True).returncode


def test_slugify_removes_vietnamese_marks():
    assert slugify("Đổi địa chỉ nhận hàng") == "doi-dia-chi-nhan-hang"


def test_tokenize_treats_composed_and_decomposed_text_the_same():
    assert tokenize("Ho\u0302\u0323p") == tokenize("H\u1ed9p")


def test_golden_ids_exist_in_the_knowledge_base():
    known = {chunk.id for chunk in load_chunks(KB)}
    referenced = {id for case in load_golden(GOLDEN) for id in case["relevant"]}
    assert referenced <= known


def test_search_ranks_the_matching_chunk_first():
    index = BM25([Chunk("a", "phí giao hàng"), Chunk("b", "quên mật khẩu")])
    assert index.search("mật khẩu", k=1)[0][0].id == "b"


def test_empty_knowledge_base_is_rejected():
    with pytest.raises(ValueError):
        BM25([])


def test_first_hit_rank():
    assert first_hit_rank(["x", "a"], ["a"]) == 2
    assert first_hit_rank(["x"], ["a"]) is None


def test_evaluate_counts_hits_and_skips_unanswerable_questions():
    index = BM25([Chunk("a", "phí giao hàng"), Chunk("b", "quên mật khẩu")])
    golden = [
        {"id": "1", "question": "phí giao hàng", "relevant": ["a"]},
        {"id": "2", "question": "quên mật khẩu", "relevant": ["a"]},
        {"id": "3", "question": "tuyển dụng", "relevant": []},
    ]
    result = evaluate(index, golden, k=1)
    assert (result["cases"], result["hit_rate"], result["mrr"]) == (2, 0.5, 0.5)
    assert [miss["id"] for miss in result["misses"]] == ["2"]


def test_gate_exit_codes():
    assert run_gate("0") == 0
    assert run_gate("1.01") == 1
