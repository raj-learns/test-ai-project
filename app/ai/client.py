from openai import OpenAI

from app.core.config import (
    OPENROUTER_API_KEY,
    AI_BASE_URL,
)

client = OpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url=AI_BASE_URL,
)