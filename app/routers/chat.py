from fastapi import APIRouter, Depends
from app.database import get_db
from app.ai.service import ask_ai
from app.services.redis_service import save_message as save_message_redis, get_messages
from app.ai.chat_service import save_message , get_chat_history
from sqlalchemy.orm import Session

router = APIRouter()


@router.post("/chat")
def chat(
    session_id: str,
    message: str,
    db: Session = Depends(get_db),
):
    # Save in Redis
    # save_message_redis(session_id, "user", message)

    # Save in PostgreSQL


    messages = [
        {
            "role": "system",
            "content": "You are a helpful AI assistant.",
        }
    ]

    messages.extend(get_chat_history(db, session_id))

    reply = ask_ai(db, session_id, message)

    # Save assistant reply in Redis
    # save_message(session_id, "assistant", reply)

    # Save assistant reply in PostgreSQL

    return {
        "reply": reply,
    }