import json
import httpx
import logging
from typing import List

logger = logging.getLogger(__name__)

OLLAMA_URL = "http://host.docker.internal:11434/api/generate"
MODEL_NAME = "llama3.2:latest"

SYSTEM_PROMPT = """
You are a review summarization assistant.

Given a list of user reviews, produce:
- A concise summary (3–4 sentences)
- Neutral, factual tone
- No bullet points
- No emojis
- No extra text

If reviews are empty, return:
"No reviews available yet."

Return ONLY plain text.
"""


async def generate_review_summary(reviews: List[str]) -> str:
    if not reviews:
        return "No reviews available yet."

    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                OLLAMA_URL,
                json={
                    "model": MODEL_NAME,
                    "prompt": "\n".join(reviews),
                    "system": SYSTEM_PROMPT,
                    "stream": False,
                },
            )

        response.raise_for_status()
        return response.json().get(
            "response",
            "Review summary not available.",
        ).strip()

    except Exception:
        logger.exception("Review summary generation failed")
        return "Review summary not available."
