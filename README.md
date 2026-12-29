# PlacementPrep

An AI interview preparation app that compares a resume with a job description, highlights skill gaps and gives feedback on mock interview answers.

## Features

- **Skill-gap analysis:** matched and missing skills, with interview questions for the role
- **Mock interview feedback:** based on a set of study notes using retrieval (RAG)
- **Evaluation script:** measures how well feedback is supported by the notes

## Tech stack

Python, Streamlit, Docling, Qdrant, FastEmbed, Groq API, Ragas

## How it works

1. Docling converts the resume PDF into text.
2. The model compares it with the job description.
3. For mock answers, Qdrant retrieves the closest notes and the model writes feedback from them.

## Getting started

Requires Python 3.12 and a [Groq API key](https://console.groq.com/keys).

```bash
python -m venv venv
venv\Scripts\activate        # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
```

Set the `GROQ_API_KEY` environment variable, then run:

```bash
streamlit run app.py
python evaluate.py           # optional quality check
```

## Limitations

- Small set of notes and only three evaluation questions
- Free API usage limits apply
- Feedback can be wrong or incomplete

## Privacy

Resume text is sent to Groq's API. Remove personal contact details before uploading.
