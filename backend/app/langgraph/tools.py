from typing import Any, Dict, List, Optional, Union
from datetime import datetime
from pydantic import BaseModel, Field
from langchain_core.tools import tool
from langchain_groq import ChatGroq
from app.config import settings
from app.models import SentimentEnum, InteractionType


# Pydantic models for tool inputs
class LogInteractionInput(BaseModel):
    """Input for LogInteractionTool"""
    raw_text: Optional[str] = Field(None, description="Raw text from user input")
    hcp_name: str = Field(..., description="Name of healthcare professional")
    notes: str = Field(..., description="Interaction notes")
    interaction_type: str = Field(default="call", description="Type of interaction")
    specialty: Optional[str] = Field(None, description="Medical specialty")
    hospital_clinic: Optional[str] = Field(None, description="Hospital or clinic name")


class EditInteractionInput(BaseModel):
    """Input for EditInteractionTool"""
    interaction_id: int = Field(..., description="ID of interaction to edit")
    updates: Dict[str, Any] = Field(..., description="Fields to update")


class FetchHCPHistoryInput(BaseModel):
    """Input for FetchHCPHistoryTool"""
    hcp_name: str = Field(..., description="Name of healthcare professional")
    limit: int = Field(default=10, description="Number of records to retrieve")


class GenerateFollowUpInput(BaseModel):
    """Input for GenerateFollowUpSuggestionsTool"""
    hcp_name: str = Field(..., description="Name of healthcare professional")
    interaction_notes: str = Field(..., description="Notes from the interaction")
    context: Optional[str] = Field(None, description="Additional context")


class SentimentAnalysisInput(BaseModel):
    """Input for SentimentAnalysisTool"""
    text: str = Field(..., description="Text to analyze for sentiment")


# Initialize LLM for tool operations
tool_llm = ChatGroq(
    model=settings.LLM_MODEL,
    temperature=settings.LLM_TEMPERATURE,
    max_tokens=settings.LLM_MAX_TOKENS,
    api_key=settings.GROQ_API_KEY,
)


@tool("log_interaction_tool")
def log_interaction_tool(
    raw_text: Optional[str] = None,
    hcp_name: str = "",
    notes: str = "",
    interaction_type: str = "call",
    specialty: Optional[str] = None,
    hospital_clinic: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Log a new HCP interaction with AI-extracted data.
    
    This tool takes raw user input or structured data and extracts:
    - HCP Name
    - Summary
    - Sentiment
    - Follow-up action
    
    Then saves to database.
    """
    from sqlalchemy.orm import Session
    from app.database import SessionLocal
    from app.services import InteractionService
    
    db: Session = SessionLocal()
    
    try:
        # Use raw_text if provided, otherwise construct from structured data
        text_to_process = raw_text or notes
        
        interaction = InteractionService.create_interaction(
            db=db,
            hcp_name=hcp_name,
            notes=text_to_process,
            interaction_type=interaction_type,
            specialty=specialty,
            hospital_clinic=hospital_clinic,
        )
        
        return {
            "status": "success",
            "interaction_id": interaction.id,
            "hcp_name": interaction.hcp_name,
            "summary": interaction.summary,
            "sentiment": interaction.sentiment.value if interaction.sentiment else None,
            "follow_up": interaction.follow_up,
            "message": "Interaction logged successfully",
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Failed to log interaction: {str(e)}",
        }
    finally:
        db.close()


@tool("edit_interaction_tool")
def edit_interaction_tool(
    interaction_id: int,
    updates: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Edit an existing interaction.
    
    Allows updates to any interaction field and saves back to database.
    """
    from sqlalchemy.orm import Session
    from app.database import SessionLocal
    from app.services import InteractionService
    
    db: Session = SessionLocal()
    
    try:
        updated_interaction = InteractionService.update_interaction(
            db=db,
            interaction_id=interaction_id,
            **updates,
        )
        
        if not updated_interaction:
            return {
                "status": "error",
                "message": f"Interaction with ID {interaction_id} not found",
            }
        
        return {
            "status": "success",
            "interaction_id": updated_interaction.id,
            "interaction": updated_interaction.to_dict(),
            "message": "Interaction updated successfully",
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Failed to update interaction: {str(e)}",
        }
    finally:
        db.close()


@tool("fetch_hcp_history_tool")
def fetch_hcp_history_tool(
    hcp_name: str,
    limit: int = 10,
) -> Dict[str, Any]:
    """
    Retrieve all past interactions for an HCP.
    
    Returns interaction history sorted by most recent first.
    """
    from sqlalchemy.orm import Session
    from app.database import SessionLocal
    from app.services import InteractionService
    
    db: Session = SessionLocal()
    
    try:
        interactions = InteractionService.get_hcp_history(db=db, hcp_name=hcp_name)
        interactions = interactions[:limit]
        
        return {
            "status": "success",
            "hcp_name": hcp_name,
            "count": len(interactions),
            "interactions": [i.to_dict() for i in interactions],
            "message": f"Retrieved {len(interactions)} interactions for {hcp_name}",
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Failed to fetch HCP history: {str(e)}",
        }
    finally:
        db.close()


@tool("generate_followup_suggestions_tool")
def generate_followup_suggestions_tool(
    hcp_name: str,
    interaction_notes: str,
    context: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate next best actions using LLM.
    
    Suggests follow-up actions based on the interaction details
    and any additional context.
    """
    from app.services import llm_service
    
    try:
        suggestions = llm_service.generate_followup_suggestions(
            hcp_name=hcp_name,
            notes=interaction_notes,
        )
        
        return {
            "status": "success",
            "hcp_name": hcp_name,
            "suggestions": suggestions,
            "message": "Follow-up suggestions generated successfully",
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Failed to generate suggestions: {str(e)}",
        }


@tool("sentiment_analysis_tool")
def sentiment_analysis_tool(text: str) -> Dict[str, Any]:
    """
    Classify sentiment of interaction text.
    
    Returns sentiment classification: positive, neutral, or negative.
    """
    from app.services import llm_service
    
    try:
        sentiment = llm_service.analyze_sentiment(text=text)
        
        return {
            "status": "success",
            "sentiment": sentiment,
            "text_preview": text[:100] + "..." if len(text) > 100 else text,
            "message": f"Sentiment analyzed: {sentiment}",
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Failed to analyze sentiment: {str(e)}",
        }


# List of all tools
INTERACTION_TOOLS = [
    log_interaction_tool,
    edit_interaction_tool,
    fetch_hcp_history_tool,
    generate_followup_suggestions_tool,
    sentiment_analysis_tool,
]
