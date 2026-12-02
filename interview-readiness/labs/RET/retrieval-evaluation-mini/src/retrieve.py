from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass

from .corpus import DOCUMENTS, Document

_TOKEN = re.compile(r"[a-z0-9]+")

# Minimal stop list for the ablation (RET-05 supporting — applied, not re-taught).
STOPWORDS = {
    "a",
    "an",
    "the",
    "and",
    "or",
    "to",
    "of",
    "in",
    "on",
    "for",
    "is",
    "are",
    "do",
    "i",
    "my",
    "how",
    "what",
    "with",
}


def tokenize(text: str, *, drop_stopwords: bool = True) -> list[str]:
    toks = _TOKEN.findall(text.lower())
    if drop_stopwords:
        toks = [t for t in toks if t not in STOPWORDS and len(t) > 1]
    return toks


@dataclass(frozen=True)
class ScoredDoc:
    doc_id: str
    score: float


class LexicalRetriever:
    """
    Tiny lexical retriever (TF · IDF cosine) for evaluation practice.

    Ablation knobs (canonical RET-05 / RET-10.03 style — small controlled change):
    - drop_stopwords: True (baseline) vs False (ablation)
    - title_boost: extra weight for title tokens (baseline 2.0 vs ablation 1.0)
    """

    def __init__(
        self,
        documents: list[Document] | None = None,
        *,
        drop_stopwords: bool = True,
        title_boost: float = 2.0,
    ) -> None:
        self.documents = documents or DOCUMENTS
        self.drop_stopwords = drop_stopwords
        self.title_boost = title_boost
        self._df: Counter[str] = Counter()
        self._doc_vecs: dict[str, dict[str, float]] = {}
        self._build()

    def _build(self) -> None:
        tokenized: dict[str, list[str]] = {}
        for d in self.documents:
            title_toks = tokenize(d.title, drop_stopwords=self.drop_stopwords)
            body_toks = tokenize(d.text, drop_stopwords=self.drop_stopwords)
            toks = body_toks + title_toks * max(1, int(self.title_boost))
            tokenized[d.doc_id] = toks
            for t in set(toks):
                self._df[t] += 1
        n = len(self.documents)
        for doc_id, toks in tokenized.items():
            tf = Counter(toks)
            vec: dict[str, float] = {}
            for term, count in tf.items():
                idf = math.log((1 + n) / (1 + self._df[term])) + 1.0
                vec[term] = (1.0 + math.log(count)) * idf
            self._doc_vecs[doc_id] = _l2(vec)

    def search(self, query: str, k: int = 3) -> list[ScoredDoc]:
        if k <= 0:
            return []
        q_toks = tokenize(query, drop_stopwords=self.drop_stopwords)
        q_tf = Counter(q_toks)
        n = len(self.documents)
        q_vec: dict[str, float] = {}
        for term, count in q_tf.items():
            idf = math.log((1 + n) / (1 + self._df.get(term, 0))) + 1.0
            q_vec[term] = (1.0 + math.log(count)) * idf
        q_vec = _l2(q_vec)
        scored = [
            ScoredDoc(doc_id=doc_id, score=_dot(q_vec, dvec))
            for doc_id, dvec in self._doc_vecs.items()
        ]
        scored.sort(key=lambda s: s.score, reverse=True)
        return scored[:k]


def _l2(vec: dict[str, float]) -> dict[str, float]:
    norm = math.sqrt(sum(v * v for v in vec.values()))
    if norm == 0.0:
        return vec
    return {k: v / norm for k, v in vec.items()}


def _dot(a: dict[str, float], b: dict[str, float]) -> float:
    if len(a) > len(b):
        a, b = b, a
    return sum(v * b.get(k, 0.0) for k, v in a.items())
