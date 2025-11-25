from sentence_transformers import SentenceTransformer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

_model = None

def get_model():
    """Loads the sentence-transformer model once."""
    global _model
    if _model is None:
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model


def embed_texts(texts: list):
    """Encodes list of texts into embeddings."""
    model = get_model()
    return model.encode(texts, convert_to_numpy=True)


def rank_candidates_by_query(query: str, candidates: list):
    """
    Adds semantic similarity scores between query and each recommendation.
    Sorts by descending similarity.
    """
    texts = [
        c.get("why", "") + " " + c.get("example_comment", "") for c in candidates
    ]
    cand_emb = embed_texts(texts)
    q_emb = embed_texts([query])[0:1]
    sims = cosine_similarity(q_emb, cand_emb)[0]

    for i, s in enumerate(sims):
        candidates[i]["semantic_similarity"] = float(s)

    candidates.sort(key=lambda x: x.get("semantic_similarity", 0), reverse=True)
    return candidates
