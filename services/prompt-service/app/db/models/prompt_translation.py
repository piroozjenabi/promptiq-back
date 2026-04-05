from sqlalchemy import ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class PromptTranslation(Base):
    __tablename__ = "prompt_translations"
    __table_args__ = (UniqueConstraint("prompt_id", "language_code", name="uq_prompt_language"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    prompt_id: Mapped[int] = mapped_column(ForeignKey("prompts.id", ondelete="CASCADE"), nullable=False)
    language_code: Mapped[str] = mapped_column(String(20), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)

    prompt: Mapped["Prompt"] = relationship(back_populates="translations")