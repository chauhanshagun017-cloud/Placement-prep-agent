import os
from docling.document_converter import DocumentConverter
from openai import OpenAI
from qdrant_client import QdrantClient, models

# Groq API (free tier with usage limits)
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
BASE_URL = "https://api.groq.com/openai/v1"
API_KEY = os.getenv("GROQ_API_KEY")
EMBED = "BAAI/bge-small-en-v1.5"  # small free model, runs on your laptop


def read_resume(path):
    """Docling: turn a PDF into clean text."""
    return DocumentConverter().convert(path).document.export_to_markdown()


def build_db(notes_path="notes.md"):
    """Qdrant: store each paragraph of the notes so it can be searched by meaning."""
    with open(notes_path, encoding="utf-8") as f:
        chunks = [p.strip() for p in f.read().split("\n\n") if p.strip()]
    db = QdrantClient(":memory:")
    size = db.get_embedding_size(EMBED)
    db.create_collection("notes", vectors_config=models.VectorParams(
        size=size, distance=models.Distance.COSINE))
    db.upload_collection(
        "notes",
        vectors=[models.Document(text=c, model=EMBED) for c in chunks],
        payload=[{"text": c} for c in chunks],
        ids=list(range(len(chunks))),
    )
    return db


def search(db, query, k=3):
    hits = db.query_points("notes", query=models.Document(text=query, model=EMBED), limit=k)
    return [p.payload["text"] for p in hits.points]


def ask(prompt, **options):
    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)
    reply = client.chat.completions.create(
        model=MODEL, messages=[{"role": "user", "content": prompt}],
        **options)
    return reply.choices[0].message.content


def skill_gap(resume, job):
    return ask(f"""Compare this resume with the job description.
List matched skills (quote the resume line as proof), missing skills, and 5 interview questions.
Do not invent skills.

RESUME:
{resume}

JOB:
{job}""")


def feedback(db, question, answer):
    contexts = search(db, question)
    notes = "\n".join(contexts)
    text = ask(f"""Give feedback in under 100 words on the student's answer using ONLY these notes.
If the notes do not cover the question, say so.
Do not add any fact, example or advice that is not written in the notes.

NOTES:
{notes}

QUESTION: {question}
ANSWER: {answer}""", reasoning_effort="low")  # faster feedback
    return text, contexts
