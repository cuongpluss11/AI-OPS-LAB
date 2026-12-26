"""Cắt tài liệu thành đoạn và tìm kiếm bằng BM25. Đây là baseline để so sánh."""

import math
import re
import unicodedata
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

K1 = 1.5
B = 0.75


@dataclass(frozen=True)
class Chunk:
    id: str
    text: str


def tokenize(text: str) -> list[str]:
    return re.findall(r"\w+", unicodedata.normalize("NFC", text).lower())


def slugify(text: str) -> str:
    decomposed = unicodedata.normalize("NFD", text.lower().replace("đ", "d"))
    return "-".join(re.findall(r"[a-z0-9]+", re.sub(r"[\u0300-\u036f]", "", decomposed)))


def load_chunks(kb_dir: Path) -> list[Chunk]:
    """Mỗi mục "##" là một đoạn, có id dạng "ten-file#ten-muc"."""
    chunks = []
    for path in sorted(kb_dir.glob("*.md")):
        for section in path.read_text(encoding="utf-8").split("\n## ")[1:]:
            heading, _, body = section.partition("\n")
            chunks.append(Chunk(f"{path.stem}#{slugify(heading)}", f"{heading}\n{body.strip()}"))
    return chunks


class BM25:
    def __init__(self, chunks: list[Chunk]) -> None:
        if not chunks:
            raise ValueError("Không có đoạn tài liệu nào để tìm kiếm")
        self.chunks = chunks
        self.counts = [Counter(tokenize(chunk.text)) for chunk in chunks]
        self.lengths = [count.total() for count in self.counts]
        self.average_length = sum(self.lengths) / len(chunks)
        document_frequency = Counter(token for count in self.counts for token in count)
        self.idf = {
            token: math.log(1 + (len(chunks) - n + 0.5) / (n + 0.5))
            for token, n in document_frequency.items()
        }

    def search(self, query: str, k: int) -> list[tuple[Chunk, float]]:
        tokens = tokenize(query)
        scored = [(chunk, self._score(tokens, i)) for i, chunk in enumerate(self.chunks)]
        return sorted(scored, key=lambda pair: pair[1], reverse=True)[:k]

    def _score(self, tokens: list[str], i: int) -> float:
        norm = K1 * (1 - B + B * self.lengths[i] / self.average_length)
        counts = self.counts[i]
        return sum(
            self.idf[token] * counts[token] * (K1 + 1) / (counts[token] + norm)
            for token in tokens
            if token in counts
        )
