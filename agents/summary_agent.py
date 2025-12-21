"""
Summary Agent
- Uses a HuggingFace summarization pipeline to create human-readable summaries
- Alternatively you can plug in an LLM API here
"""
from transformers import pipeline
from typing import List


SUM_MODEL = "sshleifer/distilbart-cnn-12-6" # small summarization model


class SummaryAgent:
def __init__(self, model_name: str = SUM_MODEL):
self.pipe = pipeline("summarization", model=model_name, truncation=True)


def summarize_changes(self, changes: dict, max_lines=5) -> str:
"""Create a combined summary from change items."""
bullets = []
if changes.get('modified'):
for m in changes['modified']:
bullets.append(f"Modified clause: {m['old_chunk'][:200]} -> {m['new_chunk'][:200]}")
if changes.get('added'):
for a in changes['added'][:max_lines]:
bullets.append(f"Added clause: {a['chunk'][:300]}")
if changes.get('removed'):
for r in changes['removed'][:max_lines]:
bullets.append(f"Removed clause: {r['chunk'][:300]}")


if not bullets:
return "No material changes detected."


joined = "\n".join(bullets)
# Use summarizer to compress into an executive summary
try:
out = self.pipe(joined, max_length=120, min_length=30)
return out[0]['summary_text']
except Exception as e:
# fallback to bullet list
return "\n".join(bullets)


if __name__ == '__main__':
sa = SummaryAgent()
example_changes = {"modified": [{"old_chunk":"old A","new_chunk":"new A"}], "added":[{"chunk":"new clause"}], "removed":[]}
print(sa.summarize_changes(example_changes))