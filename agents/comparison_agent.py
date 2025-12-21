
"""
Comparison Agent
- Builds embeddings for chunks
- Finds nearest neighbors between old and new
- Classifies chunks as unchanged / modified / added / removed
"""
from typing import List, Dict, Tuple
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


MODEL_NAME = "all-MiniLM-L6-v2"


class ComparisonAgent:
def __init__(self, model_name: str = MODEL_NAME):
self.model = SentenceTransformer(model_name)


def embed(self, texts: List[str]) -> np.ndarray:
return self.model.encode(texts, show_progress_bar=False, convert_to_numpy=True)


def compare(self, old_chunks: List[str], new_chunks: List[str], top_k=1, sim_threshold=0.75) -> Dict:
old_emb = self.embed(old_chunks) if old_chunks else np.zeros((0,384))
new_emb = self.embed(new_chunks) if new_chunks else np.zeros((0,384))


if old_emb.shape[0]==0:
return {
"added": [{"chunk": c, "idx": i} for i,c in enumerate(new_chunks)],
"removed": [],
"modified": [],
"unchanged": []
}


if new_emb.shape[0]==0:
return {
"added": [],
"removed": [{"chunk": c, "idx": i} for i,c in enumerate(old_chunks)],
"modified": [],
"unchanged": []
}


sim = cosine_similarity(new_emb, old_emb)
results = {"added": [], "removed": [], "modified": [], "unchanged": []}


# For each new chunk find best old match
matched_old = set()
for ni, row in enumerate(sim):
best_idx = int(np.argmax(row))
best_score = float(row[best_idx])
if best_score >= sim_threshold:
# consider unchanged or modified — check text diffs
if new_chunks[ni].strip() == old_chunks[best_idx].strip():
results['unchanged'].append({"new_idx": ni, "old_idx": best_idx, "chunk": new_chunks[ni], "score": best_score})
else:
results['modified'].append({"new_idx": ni, "old_idx": best_idx, "old_chunk": old_chunks[best_idx], "new_chunk": new_chunks[ni], "score": best_score})
matched_old.add(best_idx)
else:
results['added'].append({"new_idx": ni, "chunk": new_chunks[ni], "score": best_score})


# Old chunks not matched => removed
for oi in range(len(old_chunks)):
if oi not in matched_old:
results['removed'].append({"old_idx": oi, "chunk": old_chunks[oi]})


return results


if __name__ == '__main__':
# small test
agent = ComparisonAgent()
old = ["This contract starts on Jan 1.", "Service level is 99.9%."]
new = ["This contract starts on Jan 1.", "Service level is 99.5%.", "New clause added."]
print(agent.compare(old,new))