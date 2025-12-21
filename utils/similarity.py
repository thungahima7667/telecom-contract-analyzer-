"""
Helper similarity functions (not required if using ComparisonAgent directly)
"""
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np




def topk_similar(query_emb: np.ndarray, emb_matrix: np.ndarray, k=3):
sims = cosine_similarity(query_emb.reshape(1,-1), emb_matrix).flatten()
idx = np.argsort(-sims)[:k]
return idx, sims[idx]
