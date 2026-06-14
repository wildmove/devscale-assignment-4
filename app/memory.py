"""
Memory module using SQLAlchemy + SQLite.
Menyimpan conversation history per session_id.
"""

from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, String, Text, create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

DATABASE_URL = "sqlite:///./assignment4_memory.db"

engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


class ConversationMessage(Base):
    __tablename__ = "conversation_messages"

    id = Column(Integer, primary_key=True, autoincrement=True)
    session_id = Column(String(100), nullable=False, index=True)
    role = Column(String(20), nullable=False)  # "user" or "assistant"
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)


# Buat tabel kalau belum ada
Base.metadata.create_all(bind=engine)


def save_message(session_id: str, role: str, content: str) -> None:
    """Simpan satu pesan ke database."""
    with SessionLocal() as db:
        msg = ConversationMessage(
            session_id=session_id,
            role=role,
            content=content,
        )
        db.add(msg)
        db.commit()


def get_history(session_id: str, limit: int = 20) -> list[dict]:
    """Ambil history percakapan untuk session tertentu."""
    with SessionLocal() as db:
        messages = (
            db.query(ConversationMessage)
            .filter(ConversationMessage.session_id == session_id)
            .order_by(ConversationMessage.created_at.asc())
            .limit(limit)
            .all()
        )
        return [{"role": m.role, "content": m.content} for m in messages]


def clear_history(session_id: str) -> int:
    """Hapus semua history untuk satu session. Return jumlah baris yang dihapus."""
    with SessionLocal() as db:
        deleted = (
            db.query(ConversationMessage)
            .filter(ConversationMessage.session_id == session_id)
            .delete()
        )
        db.commit()
        return deleted
