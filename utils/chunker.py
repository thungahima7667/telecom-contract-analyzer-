"""
Simple chunker: split paragraphs then merge sentences until token-like limit
"""
import nltk
from typing import List


try:
_ = nltk.data.find('tokenizers/punkt')
except Exception:
nltk.download('punkt')


from nltk.tokenize import sent_tokenize


DEFAULT_MAX_SENTENCES = 6




def chunk_text(text: str, max_sentences: int = DEFAULT_MAX_SENTENCES, overlap: int = 1) -> List[str]:
if not text:
return []
paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
chunks = []
for para in paragraphs:
sents = sent_tokenize(para)
if not sents:
continue
i = 0
while i < len(sents):
block = sents[i:i+max_sentences]
chunks.append(' '.join(block))
i += max_sentences - overlap
return chunks