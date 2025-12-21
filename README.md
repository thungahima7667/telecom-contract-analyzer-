# Telecom Contract Analyzer


Autonomous multi-agent pipeline to compare two telecom contract PDFs and output a clause-level change report and human readable summary. Designed for Kaggle / GitHub submission.


## Features
- PDF parsing
- Chunking and embedding (sentence-transformers)
- Vector search (FAISS)
- Clause-level comparison (added/removed/modified)
- Summarization using HuggingFace transformers pipeline
- Outputs JSON diff + Markdown report


## How to run
1. Install requirements:


```bash
pip install -r requirements.txtECHO is on.
