"""
PDF parsing utility using PyPDF2
"""
from PyPDF2 import PdfReader




def extract_text_from_pdf(path: str) -> str:
reader = PdfReader(path)
texts = []
for page in reader.pages:
txt = page.extract_text()
if txt:
texts.append(txt)
return "\n\n".join(texts)
