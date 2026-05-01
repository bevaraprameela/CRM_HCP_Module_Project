from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from typing import List, Optional
from app.models import Interaction, SentimentEnum, InteractionType
from app.services.llm_service import llm_service


class InteractionService:

    @staticmethod
    def create_interaction(
        db: Session,
        hcp_name: str,
        notes: str,
        interaction_type: str = "call",
        specialty: Optional[str] = None,
        hospital_clinic: Optional[str] = None,
        follow_up_date: Optional[datetime] = None,
    ) -> Interaction:

        extracted_data = llm_service.extract_interaction_data(notes)
        sentiment_raw = llm_service.analyze_sentiment(notes)

        sentiment_map = {
            "positive": SentimentEnum.POSITIVE,
            "neutral": SentimentEnum.NEUTRAL,
            "negative": SentimentEnum.NEGATIVE,
        }

        interaction = Interaction(
            hcp_name=extracted_data.get("hcp_name", hcp_name),
            specialty=specialty or extracted_data.get("specialty"),
            hospital_clinic=hospital_clinic,
            interaction_type=InteractionType(interaction_type),
            notes=notes,
            summary=extracted_data.get("summary"),
            sentiment=sentiment_map.get(sentiment_raw, SentimentEnum.NEUTRAL),
            follow_up=extracted_data.get("follow_up"),
            follow_up_date=follow_up_date,
        )

        db.add(interaction)
        db.commit()
        db.refresh(interaction)

        return interaction

    @staticmethod
    def get_interaction_by_id(db: Session, interaction_id: int):
        return db.query(Interaction).filter(Interaction.id == interaction_id).first()

    @staticmethod
    def get_hcp_history(db: Session, hcp_name: str):
        return db.query(Interaction).filter(
            Interaction.hcp_name.ilike(f"%{hcp_name}%")
        ).order_by(Interaction.created_at.desc()).all()

    @staticmethod
    def update_interaction(db: Session, interaction_id: int, **kwargs):
        interaction = InteractionService.get_interaction_by_id(db, interaction_id)
        if not interaction:
            return None

        for field, value in kwargs.items():
            if value is None:
                continue

            if field == "sentiment":
                value = {
                    "positive": SentimentEnum.POSITIVE,
                    "neutral": SentimentEnum.NEUTRAL,
                    "negative": SentimentEnum.NEGATIVE,
                }.get(value.lower(), SentimentEnum.NEUTRAL)

            if field == "interaction_type":
                value = InteractionType(value)

            setattr(interaction, field, value)

        interaction.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(interaction)

        return interaction

    @staticmethod
    def get_all_interactions(db: Session, skip: int = 0, limit: int = 20):
        return (
            db.query(Interaction)
            .order_by(Interaction.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    @staticmethod
    def get_interactions_by_sentiment(
        db: Session,
        sentiment: str,
        skip: int = 0,
        limit: int = 100,
    ):
        sentiment_map = {
            "positive": SentimentEnum.POSITIVE,
            "neutral": SentimentEnum.NEUTRAL,
            "negative": SentimentEnum.NEGATIVE,
        }

        sent_enum = sentiment_map.get(sentiment.lower())

        if not sent_enum:
            return []

        return (
            db.query(Interaction)
            .filter(Interaction.sentiment == sent_enum)
            .order_by(Interaction.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    @staticmethod
    def delete_interaction(db: Session, interaction_id: int) -> bool:
        interaction = InteractionService.get_interaction_by_id(db, interaction_id)
        if not interaction:
            return False

        db.delete(interaction)
        db.commit()
        return True