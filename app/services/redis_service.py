import redis
import json

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True,
)


def save_message(session_id: str, role: str, content: str):
    key = f"chat:{session_id}"

    redis_client.rpush(
        key,
        json.dumps(
            {
                "role": role,
                "content": content,
            }
        ),
    )


def get_messages(session_id: str):
    key = f"chat:{session_id}"

    messages = redis_client.lrange(key, 0, -1)

    return [json.loads(msg) for msg in messages]

def clear_messages(session_id: str):
    redis_client.delete(f"chat:{session_id}")