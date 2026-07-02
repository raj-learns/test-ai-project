from sqlalchemy.orm import Session


def build_context(
    db: Session,
    owner_id: int,
    question: str,
) -> str:
    return ""