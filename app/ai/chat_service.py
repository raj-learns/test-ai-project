from sqlalchemy.orm import Session

from app.models.chat import ChatMessage


def save_message(
    db: Session,
    session_id: str,
    role: str,
    message: str,
):
    chat = ChatMessage(
        session_id=session_id,
        role=role,
        message=message,
    )

    db.add(chat)
    db.commit()


def get_chat_history(
    db: Session,
    session_id: str,
):
    messages = (
        db.query(ChatMessage)
        .filter(ChatMessage.session_id == session_id)
        .order_by(ChatMessage.id)
        .all()
    )

    return [
        {
            "role": message.role,
            "content": message.message,
        }
        for message in messages
    ]