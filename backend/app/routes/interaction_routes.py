from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from pydantic import BaseModel, Field
from app.database.db import get_db
from app.services import InteractionService, llm_service
from app.models import Interaction, SentimentEnum


# Pydantic schemas
class InteractionCreate(BaseModel):
    """Schema for creating an interaction"""
    hcp_name: str
    notes: str
    interaction_type: str = "call"
    specialty: Optional[str] = None
    hospital_clinic: Optional[str] = None
    follow_up_date: Optional[datetime] = None


class InteractionUpdate(BaseModel):
    """Schema for updating an interaction"""
    hcp_name: Optional[str] = None
    specialty: Optional[str] = None
    hospital_clinic: Optional[str] = None
    notes: Optional[str] = None
    summary: Optional[str] = None
    sentiment: Optional[str] = None
    follow_up: Optional[str] = None
    follow_up_date: Optional[datetime] = None


class InteractionResponse(BaseModel):
    """Schema for interaction response"""
    id: int
    hcp_name: str
    specialty: Optional[str]
    hospital_clinic: Optional[str]
    interaction_type: str
    notes: str
    summary: Optional[str]
    sentiment: Optional[str]
    follow_up: Optional[str]
    follow_up_date: Optional[datetime]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
    
    class Config:
        from_attributes = True
        # ✅ Ensure enums are serialized as their string values
        use_enum_values = True


class ChatRequest(BaseModel):
    """Schema for chat request"""
    message: str = Field(..., description="User message or interaction notes")
    hcp_name: Optional[str] = Field(None, description="Optional HCP name for context")


class ChatResponse(BaseModel):
    """Schema for chat response"""
    status: str
    extracted_data: dict
    interaction_id: Optional[int] = None
    message: str


class FollowUpSuggestions(BaseModel):
    """Schema for follow-up suggestions"""
    hcp_name: str
    suggestions: List[str]


# Create router
router = APIRouter(prefix="/api/interactions", tags=["interactions"])


@router.post("/log", response_model=InteractionResponse)
def log_interaction(
    interaction: InteractionCreate,
    db: Session = Depends(get_db),
):
    """
    Log a new HCP interaction.
    
    The API will automatically:
    - Extract HCP data from notes
    - Analyze sentiment
    - Generate summary
    - Extract follow-up suggestions
    """
    try:
        new_interaction = InteractionService.create_interaction(
            db=db,
            hcp_name=interaction.hcp_name,
            notes=interaction.notes,
            interaction_type=interaction.interaction_type,
            specialty=interaction.specialty,
            hospital_clinic=interaction.hospital_clinic,
            follow_up_date=interaction.follow_up_date,
        )
        
        return new_interaction
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/chat", response_model=ChatResponse)
def chat_interaction(
    request: ChatRequest,
    db: Session = Depends(get_db),
):
    """
    Handle conversational interaction logging.
    
    User types interaction notes in chat format.
    API extracts data and returns preview for confirmation.
    """
    try:
        # Extract data from message
        extracted_data = llm_service.extract_interaction_data(request.message)
        
        # Analyze sentiment
        sentiment = llm_service.analyze_sentiment(request.message)
        extracted_data["sentiment"] = sentiment
        
        # Create interaction
        hcp_name = extracted_data.get("hcp_name") or request.hcp_name or "Unknown"
        
        interaction = InteractionService.create_interaction(
            db=db,
            hcp_name=hcp_name,
            notes=request.message,
            interaction_type=extracted_data.get("interaction_type", "call"),
        )
        
        return ChatResponse(
            status="success",
            extracted_data=extracted_data,
            interaction_id=interaction.id,
            message="Interaction extracted and logged successfully",
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


# ✅ SPECIFIC ROUTES FIRST (before parameterized routes)
@router.get("/sentiment/{sentiment}", response_model=List[InteractionResponse])
def get_by_sentiment(
    sentiment: str,
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
):
    """Get interactions filtered by sentiment"""
    try:
        if sentiment not in ["positive", "neutral", "negative"]:
            raise HTTPException(
                status_code=400,
                detail="Sentiment must be positive, neutral, or negative"
            )
        
        interactions = InteractionService.get_interactions_by_sentiment(
            db=db,
            sentiment=sentiment,
            skip=skip,
            limit=limit,
        )
        return interactions
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/hcp/{hcp_name}", response_model=List[InteractionResponse])
def get_hcp_history(
    hcp_name: str,
    db: Session = Depends(get_db),
    limit: int = Query(10, ge=1, le=100),
):
    """
    Retrieve all interactions for an HCP.
    
    Returns interactions sorted by most recent first.
    """
    try:
        interactions = InteractionService.get_hcp_history(db=db, hcp_name=hcp_name)
        return interactions[:limit]
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


# ✅ PARAMETERIZED ROUTES NEXT
@router.get("/", response_model=List[InteractionResponse])
def list_interactions(
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
):
    """
    List all interactions with pagination.
    """
    try:
        interactions = InteractionService.get_all_interactions(
            db=db,
            skip=skip,
            limit=limit,
        )
        return interactions
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put("/{interaction_id}", response_model=InteractionResponse)
def edit_interaction(
    interaction_id: int,
    updates: InteractionUpdate,
    db: Session = Depends(get_db),
):
    """Update an existing interaction"""
    try:
        update_dict = updates.dict(exclude_unset=True)
        
        updated_interaction = InteractionService.update_interaction(
            db=db,
            interaction_id=interaction_id,
            **update_dict,
        )
        
        if not updated_interaction:
            raise HTTPException(status_code=404, detail="Interaction not found")
        
        return updated_interaction
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{interaction_id}", response_model=InteractionResponse)
def get_interaction(
    interaction_id: int,
    db: Session = Depends(get_db),
):
    """Get a specific interaction"""
    try:
        interaction = InteractionService.get_interaction_by_id(db=db, interaction_id=interaction_id)
        
        if not interaction:
            raise HTTPException(status_code=404, detail="Interaction not found")
        
        return interaction
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/followup-suggestions")
def get_followup_suggestions(
    request: ChatRequest,
    db: Session = Depends(get_db),
):
    """Generate follow-up suggestions for an interaction"""
    try:
        hcp_name = request.hcp_name or "Unknown HCP"
        
        suggestions = llm_service.generate_followup_suggestions(
            hcp_name=hcp_name,
            notes=request.message,
        )
        
        return {
            "status": "success",
            "hcp_name": hcp_name,
            "suggestions": suggestions,
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{interaction_id}")
def delete_interaction(
    interaction_id: int,
    db: Session = Depends(get_db),
):
    """Delete an interaction"""
    try:
        success = InteractionService.delete_interaction(db=db, interaction_id=interaction_id)
        
        if not success:
            raise HTTPException(status_code=404, detail="Interaction not found")
        
        return {
            "status": "success",
            "message": f"Interaction {interaction_id} deleted successfully",
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
