from app.ai import history
from app.ai.client import client
# from app.ai.history import get_history, save_history
from app.core.config import AI_MODEL
from sqlalchemy.orm import Session
from app.ai.chat_service import save_message
from app.ai.chat_service import get_chat_history
from app.services.context_service import get_database_context

def ask_ai(db: Session, session_id: str, message: str) -> str:
    db_messages = get_chat_history(db, session_id)
    database_context = get_database_context(db)
    history = [
    {
        "role": "system",
        "content":( 
            "You are a helpful AI assistant.\n\n"
            f"Database Context:\n{database_context}"
            ),
    }
    ]
    
    history.extend(db_messages)

    history.append(
        {
        "role": "user",
        "content": message,
       }
    ) 
    
    save_message(
    db=db,
    session_id=session_id,
    role="user",
    message=message)

    response = client.chat.completions.create(
        model=AI_MODEL,
        messages=history,
    )
    reply = response.choices[0].message.content
    
    save_message(
    db=db,
    session_id=session_id,
    role="assistant",
    message=reply,
    )

    history.append(
        {
            "role": "assistant",
            "content": reply,
        }
    )
    
    return reply