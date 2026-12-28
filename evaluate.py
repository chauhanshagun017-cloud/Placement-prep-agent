"""Ragas: check that the feedback sticks to the notes (1.0 = fully supported)."""
import asyncio
import os
from openai import AsyncOpenAI
from ragas.llms import llm_factory
from ragas.metrics.collections import Faithfulness
import core

TESTS = [
    ("What is overfitting?", "When the model memorises training data."),
    ("What is a primary key?", "A column that identifies each row."),
    ("Difference between list and tuple?", "A list can be changed, a tuple cannot."),
]


async def main():
    client = AsyncOpenAI(api_key=core.API_KEY, base_url=core.BASE_URL)
    scorer = Faithfulness(llm=llm_factory(core.MODEL, client=client, max_tokens=4000))
    db = core.build_db()
    scores = []
    for question, answer in TESTS:
        text, contexts = core.feedback(db, question, answer)
        result = await scorer.ascore(
            user_input=question, response=text, retrieved_contexts=contexts)
        scores.append(result.value)
        print(question, "->", round(result.value, 2))
    print("Average faithfulness:", round(sum(scores) / len(scores), 2))


asyncio.run(main())
