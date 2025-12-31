from sqlalchemy import Integer, ForeignKey, Boolean, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.database import Base, TimestampMixin

class Feedback(Base, TimestampMixin):
    __tablename__ = "feedback"

    id: Mapped[int] = mapped_column(primary_key=True)
    advisory_id: Mapped[int] = mapped_column(ForeignKey("advisories.id"), unique=True, nullable=False)
    
    is_helpful: Mapped[bool] = mapped_column(Boolean, nullable=True)
    comments: Mapped[str] = mapped_column(Text, nullable=True) # Transcribed comment
    outcome_reported: Mapped[str] = mapped_column(Text, nullable=True) # E.g., "Crop recovered"
    
    # Relationships
    advisory = relationship("Advisory", back_populates="feedback")

    def __repr__(self):
        return f"<Feedback {self.id} - Helpful: {self.is_helpful}>"
