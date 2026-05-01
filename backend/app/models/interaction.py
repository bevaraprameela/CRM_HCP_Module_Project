from sqlalchemy import Column, String, Text, DateTime, Integer, Enum as SQLEnum
from sqlalchemy.sql import func
from enum import Enum
from app.database.db import Base


class SentimentEnum(str, Enum):
    POSITIVE = "positive"
    NEUTRAL = "neutral"
    NEGATIVE = "negative"


class InteractionType(str, Enum):
    VISIT = "visit"
    CALL = "call"
    EMAIL = "email"


class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)
    hcp_name = Column(String(255), index=True, nullable=False)
    specialty = Column(String(255), nullable=True)
    hospital_clinic = Column(String(255), nullable=True)

    interaction_type = Column(SQLEnum(InteractionType), nullable=False)

    notes = Column(Text, nullable=False)
    summary = Column(Text, nullable=True)

    sentiment = Column(SQLEnum(SentimentEnum), nullable=True)

    follow_up = Column(String(500), nullable=True)
    follow_up_date = Column(DateTime, nullable=True)

    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())