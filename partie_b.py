"""TP5 - Partie B : Comparaison TF-IDF vs BM25 sur un corpus avec spam."""

from collections import Counter
import math
from statistics import mean

from corpus import CORPUS
from partie_a import tf_sat

QUERY = "blockchain sécurité"


def build_stats(corpus):
    """Prépare les tokens, fréquences (tf, df), longueurs et avgdl via Counter et mean."""
    tokenized = {doc_id: text.split() for doc_id, text in corpus.items()}
    tf_docs = {doc_id: Counter(tokens) for doc_id, tokens in tokenized.items()}
    doc_len = {doc_id: len(tokens) for doc_id, tokens in tokenized.items()}
    avgdl = mean(doc_len.values())
    df = Counter(term for tokens in tokenized.values() for term in set(tokens))
    return tf_docs, doc_len, avgdl, df, len(corpus)


def idf_bm25(term, df, N):
    """IDF(t) = ln(1 + (N - df_t + 0.5) / (df_t + 0.5))."""
    df_t = df.get(term, 0)
    return math.log(1.0 + (N - df_t + 0.5) / (df_t + 0.5))


def idf_tfidf(term, df, N):
    """IDF TF-IDF classique : ln(N / df_t)."""
    df_t = df.get(term, 0)
    return math.log(N / df_t) if df_t > 0 else 0.0


def score_tfidf(query_terms, corpus_stats):
    """Score TF-IDF linéaire : somme sur t de tf(t, D) * ln(N / df_t)."""
    tf_docs, _, _, df, N = corpus_stats
    idfs = {t: idf_tfidf(t, df, N) for t in query_terms}
    return {
        doc_id: sum(tf[t] * idfs[t] for t in query_terms)
        for doc_id, tf in tf_docs.items()
    }


def score_bm25(query_terms, corpus_stats, k1=1.2, b=0.75):
    """Score BM25 complet : somme sur t de IDF(t) * TF_sat(t, D)."""
    tf_docs, doc_len, avgdl, df, N = corpus_stats
    idfs = {t: idf_bm25(t, df, N) for t in query_terms}
    return {
        doc_id: sum(
            idfs[t] * tf_sat(tf[t], k1=k1, b=b, dl=doc_len[doc_id], avgdl=avgdl)
            for t in query_terms
        )
        for doc_id, tf in tf_docs.items()
    }


def rank_scores(scores):
    """Trie les documents par score décroissant (puis DocID croissant)."""
    return sorted(scores.items(), key=lambda item: (-item[1], item[0]))


def question_b2(query_terms):
    """B2 : Statistiques du corpus, IDF et classement TF-IDF vs BM25."""
    stats = build_stats(CORPUS)
    _, doc_len, avgdl, df, N = stats

    print("=== B2 : Statistiques du corpus ===")
    for doc_id, length in doc_len.items():
        print(f"  |{doc_id}| = {length}")
    print(f"  avgdl = {avgdl:.2f}\n")

    print("=== B2 : IDF des termes de la requête ===")
    for t in query_terms:
        print(
            f"  {t:<12} | df = {df[t]} | IDF_BM25 = {idf_bm25(t, df, N):.4f} "
            f"| IDF_TFIDF = {idf_tfidf(t, df, N):.4f}"
        )
    print()

    tfidf_ranked = rank_scores(score_tfidf(query_terms, stats))
    bm25_ranked = rank_scores(score_bm25(query_terms, stats, k1=1.2, b=0.75))

    print("=== B2 : Classement TF-IDF vs BM25 (k1 = 1.2, b = 0.75) ===")
    print("  TF-IDF :", [(d, round(s, 4)) for d, s in tfidf_ranked])
    print("  BM25   :", [(d, round(s, 4)) for d, s in bm25_ranked])
    print()


def question_b3(query_terms, b=0.75):
    """B3 : Impact de k1 sur le classement BM25."""
    stats = build_stats(CORPUS)
    k1_values = [0.01, 0.5, 1.2, 2, 5, 10, 50]

    print(f"=== B3 : Classement BM25 selon k1 (b = {b}) ===")
    for k1 in k1_values:
        scores = score_bm25(query_terms, stats, k1=k1, b=b)
        ranked = rank_scores(scores)
        order = " > ".join(d for d, _ in ranked)
        print(
            f"  k1 = {k1:<5} | D1 = {scores['D1']:.4f}, D2 = {scores['D2']:.4f}, "
            f"D3 = {scores['D3']:.4f} | {order}"
        )
    print()


def question_b4(query_terms):
    """B4 : Variation de n répétitions de 'blockchain' dans D1 (k1 = 1.2, b = 0.75)."""
    k1, b = 1.2, 0.75
    n_values = [1, 5, 20, 100, 1000]

    print("=== B4 : Effet du bourrage dans D1 (k1 = 1.2, b = 0.75) ===")
    for n in n_values:
        corpus_mod = {**CORPUS, "D1": "blockchain " * n}
        stats = build_stats(corpus_mod)
        _, _, avgdl, df, N = stats
        borne_d1 = idf_bm25("blockchain", df, N) * (k1 + 1)
        scores = score_bm25(query_terms, stats, k1=k1, b=b)
        print(
            f"  n = {n:<4} | avgdl = {avgdl:>6.2f} | D1 = {scores['D1']:.4f} "
            f"(borne = {borne_d1:.4f}) | D2 = {scores['D2']:.4f}"
        )
    print()


def question_b5(query_terms):
    """B5 : Effet de b in {0, 0.75, 1} sur le classement pour différents k1."""
    print("=== B5 : Effet de b pour b in {0, 0.75, 1} ===")
    for b in [0, 0.75, 1]:
        question_b3(query_terms, b=b)


def main():
    query_terms = QUERY.split()
    question_b2(query_terms)
    question_b3(query_terms)
    question_b4(query_terms)
    question_b5(query_terms)


if __name__ == "__main__":
    main()
