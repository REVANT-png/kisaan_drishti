from sqlalchemy import String, Integer, JSON, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.database import Base, TimestampMixin

class Farmer(Base, TimestampMixin):
    __tablename__ = "farmers"

    id: Mapped[int] = mapped_column(primary_key=True)
    phone_number: Mapped[str] = mapped_column(String, unique=True, index=True, nullable=False)
    
    # Demographics (Optional)
    name: Mapped[str] = mapped_column(String, nullable=True)
    village: Mapped[str] = mapped_column(String, nullable=True)
    district: Mapped[str] = mapped_column(String, nullable=True)
    state: Mapped[str] = mapped_column(String, nullable=True)
    
    # Farming Details
    land_size: Mapped[str] = mapped_column(String, nullable=True) # e.g., "2 acres"
    irrigation_type: Mapped[str] = mapped_column(String, nullable=True) # e.g., "Tube well"
    primary_crops: Mapped[dict] = mapped_column(JSON, default=list) # List of crops
    
    # System Preferences
    language_preference: Mapped[str] = mapped_column(String, default="hi") # Default Hindi
    is_registered: Mapped[bool] = mapped_column(Boolean, default=False)
    
    # Relationships
    calls = relationship("Call", back_populates="farmer", cascade="all, delete-orphan")
    advisories = relationship("Advisory", back_populates="farmer")

    def __repr__(self):
        return f"<Farmer {self.phone_number}>"
