import json

from app.redis_client import redis_client


def get_history(session_id: str):
    history = redis_client.get(f"chat:{session_id}")

    if history:
        return json.loads(history)

    return []


def save_history(session_id: str, history):
    redis_client.set(
        f"chat:{session_id}",
        json.dumps(history),
        ex=3600,
    )