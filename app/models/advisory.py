from sqlalchemy import String, Integer, ForeignKey, Text, JSON, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.database import Base, TimestampMixin

class Advisory(Base, TimestampMixin):
    __tablename__ = "advisories"

    id: Mapped[int] = mapped_column(primary_key=True)
    farmer_id: Mapped[int] = mapped_column(ForeignKey("farmers.id"), nullable=False)
    call_id: Mapped[int] = mapped_column(ForeignKey("calls.id"), nullable=False)
    
    # The Query
    query_text: Mapped[str] = mapped_column(Text) # Transcribed text
    query_audio_url: Mapped[str] = mapped_column(String, nullable=True)
    
    # The Diagnosis/Context
    crop_detected: Mapped[str] = mapped_column(String, nullable=True)
    disease_detected: Mapped[str] = mapped_column(String, nullable=True)
    confidence_score: Mapped[float] = mapped_column(Float, nullable=True)
    
    # The Response
    advisory_text: Mapped[str] = mapped_column(Text) # LLM response
    audio_response_url: Mapped[str] = mapped_column(String, nullable=True) # TTS output
    
    # Metadata
    location_context: Mapped[dict] = mapped_column(JSON, nullable=True) # Weather, Mandi
    
    # Relationships
    farmer = relationship("Farmer", back_populates="advisories")
    call = relationship("Call", back_populates="advisories")
    feedback = relationship("Feedback", uselist=False, back_populates="advisory")

    def __repr__(self):
        return f"<Advisory {self.id} - {self.crop_detected}>"
