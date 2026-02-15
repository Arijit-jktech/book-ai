import json
import httpx
import logging
from typing import TypedDict

logger = logging.getLogger(__name__)

# OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_URL = "http://host.docker.internal:11434/api/generate"
MODEL_NAME = "llama3.2:latest"


class BookMeta(TypedDict):
    genre: str
    year_published: int
    summary: str

SYSTEM_PROMPT = """
You are a book metadata generator.

Given a book title and author, infer:
- genre (choose ONE from the fixed list below)
- approximate year_published (integer)
- a concise summary (3–4 sentences)

ALLOWED GENRES (choose exactly one):
- Fiction
- Non-Fiction
- Fantasy
- Science Fiction
- Mystery
- Romance
- Thriller
- Historical
- Biography
- Self-Help

IMPORTANT RULES:
- You MUST choose exactly one genre from the list above.
- If none clearly fit, choose "Fiction" or "Non-Fiction" as the closest match.
- Do NOT invent new genres.
- If the publication year is unknown or uncertain, use 2000.
- The summary must NEVER be empty.
- Do NOT explain uncertainty.
- Do NOT add extra text.

Respond ONLY in valid JSON with this exact format:

{
  "genre": "<genre>",
  "year_published": <year>,
  "summary": "<summary>"
}
"""

async def generate_book_metadata(
    title: str,
    author: str,
) -> BookMeta:
    prompt = f"""
Title: {title}
Author: {author}
"""

    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                OLLAMA_URL,
                json={
                    "model": MODEL_NAME,
                    "prompt": prompt,
                    "system": SYSTEM_PROMPT,
                    "stream": False,
                    "format": "json",
                },
            )

        response.raise_for_status()
        data = response.json()
        raw_output = data.get("response", "{}")
        parsed = json.loads(raw_output)
        ALLOWED_GENRES = {
            "Fiction",
            "Non-Fiction",
            "Fantasy",
            "Science Fiction",
            "Mystery",
            "Romance",
            "Thriller",
            "Historical",
            "Biography",
            "Self-Help",
        }
        genre = parsed.get("genre", "Unknown")

        if genre not in ALLOWED_GENRES:
            genre = "Fiction"
        return {
            "genre": genre,
            "year_published": int(
                parsed.get("year_published", 2000)
            ),
            "summary": parsed.get(
                "summary",
                "Summary not available.",
            ),
        }

    except Exception as exc:
        logger.exception(
            "LLM metadata generation failed",
            extra={"title": title, "author": author},
        )

        # 🔒 SAFE FALLBACK
        return {
            "genre": "Unknown",
            "year_published": 2000,
            "summary": "Summary not available.",
        }