import re
from pypdf import PdfReader

def extract_text_from_pdf(uploaded_file) -> str:
    """Extracts raw text from an uploaded PDF file object."""
    reader = PdfReader(uploaded_file)
    text = []
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text.append(page_text)
    return "\n".join(text)

def clean_text(text: str) -> str:
    """Lowercases and removes special characters while keeping tech symbols like C++, C#, Node.js."""
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s\+\#\.]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text