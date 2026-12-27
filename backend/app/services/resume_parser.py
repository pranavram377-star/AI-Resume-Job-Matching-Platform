import io, re
from pypdf import PdfReader
from docx import Document

SKILLS = ["python","java","javascript","typescript","react","next.js","node.js","fastapi","spring boot","sql","postgresql","mongodb","aws","azure","gcp","docker","kubernetes","git","machine learning","deep learning","nlp","tensorflow","pytorch","langchain","rest api","tailwind css","html","css"]

def extract_text(filename: str, data: bytes) -> str:
    if filename.lower().endswith(".pdf"):
        return "\n".join((p.extract_text() or "") for p in PdfReader(io.BytesIO(data)).pages)
    if filename.lower().endswith(".docx"):
        doc = Document(io.BytesIO(data))
        return "\n".join(p.text for p in doc.paragraphs)
    return data.decode("utf-8", errors="ignore")

def extract_skills(text: str) -> list[str]:
    t = text.lower()
    return sorted({s for s in SKILLS if re.search(r"(?<!\w)" + re.escape(s) + r"(?!\w)", t)})

def ats_score(text: str) -> float:
    skills = extract_skills(text)
    sections = sum(1 for x in ["experience","education","projects","skills","certifications"] if x in text.lower())
    return round(min(100, len(skills)*3 + sections*8 + min(len(text)/80, 20)), 1)
