import re
from pathlib import Path
import numpy as np
from rank_bm25 import BM25Okapi
from sentence_transformers import CrossEncoder, SentenceTransformer

from dataset import CHUNKS, EVAL_QUERIES


def tokenize(text: str) -> list[str]:
    """Preserve alphanumeric model codes (e.g. mx450, e-714, ecg-2350) alongside words."""
    return re.findall(r"[a-zA-Z0-9\u0B80-\u0BFF]+(?:-[a-zA-Z0-9]+)*", text.lower())


class HybridRerankRetriever:
    def __init__(self, chunks: list[dict]) -> None:
        self.chunks = chunks
        self.corpus_texts = [c["text"] for c in chunks]

        # Multilingual dense embedder (handles Tamil + English)
        self.embedder = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
        self.doc_embeddings = self.embedder.encode(self.corpus_texts, normalize_embeddings=True)

        # Sparse BM25 keyword index
        tokenized_corpus = [tokenize(text) for text in self.corpus_texts]
        self.bm25 = BM25Okapi(tokenized_corpus)

        # Multilingual cross-encoder reranker (supports Tamil & English)
        self.reranker = CrossEncoder("cross-encoder/mmarco-mMiniLMv2-L12-H384-v1")

    def dense_search(self, query: str, top_k: int = 20) -> list[str]:
        q_emb = self.embedder.encode([query], normalize_embeddings=True)[0]
        scores = np.dot(self.doc_embeddings, q_emb)
        ranked_indices = np.argsort(scores)[::-1][:top_k]
        return [self.chunks[i]["id"] for i in ranked_indices]

    def bm25_search(self, query: str, top_k: int = 20) -> list[str]:
        q_tokens = tokenize(query)
        scores = self.bm25.get_scores(q_tokens)
        ranked_indices = np.argsort(scores)[::-1][:top_k]
        return [self.chunks[i]["id"] for i in ranked_indices]

    def hybrid_rrf(self, query: str, top_k: int = 20, rrf_k: int = 60) -> list[str]:
        """Merge dense and BM25 ranked lists using Reciprocal Rank Fusion (RRF)."""
        dense_ids = self.dense_search(query, top_k=top_k)
        bm25_ids = self.bm25_search(query, top_k=top_k)

        rrf_scores: dict[str, float] = {}
        for rank, doc_id in enumerate(dense_ids, start=1):
            rrf_scores[doc_id] = rrf_scores.get(doc_id, 0.0) + 1.0 / (rrf_k + rank)
        for rank, doc_id in enumerate(bm25_ids, start=1):
            rrf_scores[doc_id] = rrf_scores.get(doc_id, 0.0) + 1.0 / (rrf_k + rank)

        sorted_ids = sorted(rrf_scores, key=lambda d: rrf_scores[d], reverse=True)
        return sorted_ids[:top_k]

    def hybrid_rerank(self, query: str, candidate_k: int = 20, final_k: int = 5) -> list[str]:
        """Retrieve top-20 via RRF, then rerank down to top-5 with cross-encoder."""
        candidate_ids = self.hybrid_rrf(query, top_k=candidate_k)
        id_to_text = {c["id"]: c["text"] for c in self.chunks}
        pairs = [(query, id_to_text[doc_id]) for doc_id in candidate_ids]

        ce_scores = self.reranker.predict(pairs)
        reranked = sorted(zip(candidate_ids, ce_scores), key=lambda x: x[1], reverse=True)
        return [doc_id for doc_id, _ in reranked[:final_k]]


def hit_at_k(ranked_ids: list[str], expected_id: str, k: int) -> bool:
    return expected_id in ranked_ids[:k]


def main() -> None:
    retriever = HybridRerankRetriever(CHUNKS)

    rows = []
    dense_h1 = dense_h3 = 0
    hybrid_h1 = hybrid_h3 = 0
    rerank_h1 = rerank_h3 = 0

    for item in EVAL_QUERIES:
        q = item["query"]
        exp = item["expected_id"]

        d_ids = retriever.dense_search(q, top_k=5)
        h_ids = retriever.hybrid_rrf(q, top_k=5)
        r_ids = retriever.hybrid_rerank(q, candidate_k=20, final_k=5)

        dense_h1 += int(hit_at_k(d_ids, exp, 1))
        dense_h3 += int(hit_at_k(d_ids, exp, 3))
        hybrid_h1 += int(hit_at_k(h_ids, exp, 1))
        hybrid_h3 += int(hit_at_k(h_ids, exp, 3))
        rerank_h1 += int(hit_at_k(r_ids, exp, 1))
        rerank_h3 += int(hit_at_k(r_ids, exp, 3))

        rows.append(
            f"| {item['id']} | {item['lang']} | {exp} | "
            f"{'PASS' if hit_at_k(d_ids, exp, 3) else 'MISS'} ({d_ids[0]}) | "
            f"{'PASS' if hit_at_k(h_ids, exp, 3) else 'MISS'} ({h_ids[0]}) | "
            f"{'PASS' if hit_at_k(r_ids, exp, 3) else 'MISS'} ({r_ids[0]}) |"
        )

    n = len(EVAL_QUERIES)
    report = f"""# Retrieval Benchmark: Dense vs Hybrid (RRF) vs Hybrid + Cross-Encoder Rerank

## Summary Metrics (10 Mixed Tamil / Tanglish / English Queries)

| Pipeline Stage | Hit@1 | Hit@3 | Notes |
| :--- | :---: | :---: | :--- |
| **1. Baseline (Dense Multilingual SBERT)** | {dense_h1}/{n} | {dense_h3}/{n} | Strong on pure semantic queries, weaker on exact model/error codes |
| **2. Hybrid (Dense + BM25 via RRF)** | {hybrid_h1}/{n} | {hybrid_h3}/{n} | BM25 boosts exact equipment model numbers (`MX450`, `ECG-2350`, `E-714`) |
| **3. Hybrid (Top-20) + Cross-Encoder Rerank (Top-5)** | {rerank_h1}/{n} | {rerank_h3}/{n} | Jointly scores query-document pairs for highest top-1 precision |

## Per-Query Breakdown (Hit@3 & Top-1 Pick)

| Query ID | Language | Expected | Baseline Dense | Hybrid (RRF) | Hybrid + Rerank |
| :--- | :--- | :---: | :---: | :---: | :---: |
{chr(10).join(rows)}
"""
    Path("benchmark.md").write_text(report, encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()