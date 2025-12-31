from sqlalchemy import String, Integer, ForeignKey, Enum as SqEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.database import Base, TimestampMixin
import enum

class CallStatus(str, enum.Enum):
    INITIATED = "initiated"
    RINGING = "ringing"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    BUSY = "busy"
    NO_ANSWER = "no_answer"
    MISSED = "missed"

class CallDirection(str, enum.Enum):
    INBOUND = "inbound" # Missed call from farmer
    OUTBOUND = "outbound" # Callback to farmer

class Call(Base, TimestampMixin):
    __tablename__ = "calls"

    id: Mapped[int] = mapped_column(primary_key=True)
    farmer_id: Mapped[int] = mapped_column(ForeignKey("farmers.id"), nullable=False)
    
    # Telephony Details
    call_sid: Mapped[str] = mapped_column(String, unique=True, index=True) # Exotel/Twilio SID
    direction: Mapped[CallDirection] = mapped_column(SqEnum(CallDirection), default=CallDirection.OUTBOUND)
    status: Mapped[CallStatus] = mapped_column(SqEnum(CallStatus), default=CallStatus.INITIATED)
    duration: Mapped[int] = mapped_column(Integer, default=0) # Seconds
    recording_url: Mapped[str] = mapped_column(String, nullable=True)
    
    # Session Details
    language_detected: Mapped[str] = mapped_column(String, nullable=True)
    
    # Relationships
    farmer = relationship("Farmer", back_populates="calls")
    advisories = relationship("Advisory", back_populates="call")

    def __repr__(self):
        return f"<Call {self.call_sid} - {self.status}>"
