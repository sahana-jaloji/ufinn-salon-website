"""Lightweight PDF retrieval for the U Finn Salon chatbot.

No PyTorch, sentence-transformers, LangChain, or ChromaDB is loaded.
"""
import os
import re
from pathlib import Path
from collections import Counter

from dotenv import load_dotenv
from groq import Groq
from pypdf import PdfReader

BASE_DIR = Path(__file__).resolve().parent.parent
KNOWLEDGE_BASE_PATH = BASE_DIR / "Knowledge"
load_dotenv(Path(__file__).resolve().parent / ".env")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY is missing. Add it in Render Environment Variables.")

# Keep each PDF page as a small text passage. This salon knowledge base is small,
# so keyword retrieval avoids loading a large embedding model into RAM.
def _load_passages():
    passages = []
    if not KNOWLEDGE_BASE_PATH.exists():
        print(f"Knowledge folder not found: {KNOWLEDGE_BASE_PATH}")
        return passages

    for pdf_path in sorted(KNOWLEDGE_BASE_PATH.glob("*.pdf")):
        try:
            reader = PdfReader(str(pdf_path))
            for page_number, page in enumerate(reader.pages, start=1):
                text = (page.extract_text() or "").strip()
                if text:
                    # Split long pages into overlapping passages for better matching.
                    step = 850
                    for start in range(0, len(text), 750):
                        chunk = text[start:start + step].strip()
                        if chunk:
                            passages.append({
                                "source": pdf_path.name,
                                "page": page_number,
                                "text": chunk,
                            })
        except Exception as exc:
            print(f"Could not read {pdf_path.name}: {exc}")
    print(f"Loaded {len(passages)} knowledge passages from PDFs")
    return passages


class LightweightRetriever:
    def __init__(self, passages):
        self.passages = passages

    @staticmethod
    def _terms(text):
        words = re.findall(r"[a-z0-9]+", text.lower())
        ignored = {"the", "and", "for", "are", "you", "your", "what", "where", "when", "how", "can", "does", "with", "from", "this", "that", "have", "has", "was", "will", "our", "about", "please"}
        return [word for word in words if len(word) > 2 and word not in ignored]

    def retrieve(self, query, top_k=4, score_threshold=0):
        query_terms = set(self._terms(query))
        if not query_terms:
            return []
        ranked = []
        for item in self.passages:
            passage_terms = set(self._terms(item["text"]))
            score = len(query_terms & passage_terms)
            if score > score_threshold:
                ranked.append((score, item))
        ranked.sort(key=lambda pair: pair[0], reverse=True)
        return [item for _, item in ranked[:top_k]]


rag_retriever = LightweightRetriever(_load_passages())
# Preserve the variable name expected by backend/app.py.
llm = Groq(api_key=GROQ_API_KEY)


def generate_output(query, rag_retriever, llm, top_k=4):
    matches = rag_retriever.retrieve(query, top_k=top_k)
    context = "\n\n".join(
        f"Source: {item['source']} (page {item['page']})\n{item['text']}"
        for item in matches
    )
    if not context:
        context = "No matching passage was found in the salon knowledge documents. Do not invent salon-specific details."

    prompt = f"""You are the helpful customer-service assistant for U Finn Unisex Salon.
Answer the customer's question using only the salon information in the context below.
If the context does not contain the answer, say you cannot confirm that detail and suggest contacting the salon directly.
Be friendly, concise, and do not invent prices, services, timings, or policies.

SALON KNOWLEDGE:
{context}

CUSTOMER QUESTION:
{query}
"""
    response = llm.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        max_tokens=500,
    )
    return response.choices[0].message.content or "Sorry, I couldn't generate an answer. Please contact U Finn Salon directly."
