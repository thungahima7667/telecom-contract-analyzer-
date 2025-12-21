"""
Supervisor Agent
- Orchestrates the pipeline: load PDFs, chunk, compare, summarize, save outputs
"""
from pathlib import Path
from utils.pdf_parser import extract_text_from_pdf
from utils.chunker import chunk_text
from agents.comparison_agent import ComparisonAgent
from agents.summary_agent import SummaryAgent
import json


class SupervisorAgent:
def __init__(self, out_dir: str = 'outputs'):
self.comparison = ComparisonAgent()
self.summarizer = SummaryAgent()
self.out_dir = Path(out_dir)
self.out_dir.mkdir(parents=True, exist_ok=True)


def run(self, old_pdf: str, new_pdf: str):
old_text = extract_text_from_pdf(old_pdf)
new_text = extract_text_from_pdf(new_pdf)


old_chunks = chunk_text(old_text)
new_chunks = chunk_text(new_text)


changes = self.comparison.compare(old_chunks, new_chunks)
summary = self.summarizer.summarize_changes(changes)


report = {
'old_file': old_pdf,
'new_file': new_pdf,
'counts': {k: len(v) for k,v in changes.items()},
'changes': changes,
'executive_summary': summary
}


out_json = self.out_dir / 'report.json'
out_md = self.out_dir / 'report.md'
with open(out_json, 'w', encoding='utf-8') as f:
json.dump(report, f, indent=2, ensure_ascii=False)


with open(out_md, 'w', encoding='utf-8') as f:
f.write(f"# Contract Comparison Report\n\n")
f.write(f"**Old file:** {old_pdf}\n\n")
f.write(f"**New file:** {new_pdf}\n\n")
f.write("## Executive Summary\n\n")
f.write(summary + "\n\n")
f.write("## Change Counts\n\n")
for k,v in report['counts'].items():
f.write(f"- {k}: {v}\n")


print(f"Report written to {out_json} and {out_md}")


sup.run('data/old_contract.pdf','data/new_contract.pdf')