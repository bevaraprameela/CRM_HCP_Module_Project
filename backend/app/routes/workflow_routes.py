from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any
from app.langgraph import run_interaction_workflow


class WorkflowRequest(BaseModel):
    """Request model for workflow execution"""
    input: str


router = APIRouter(prefix="/api/workflow", tags=["workflow"])


@router.post("/process")
def process_workflow(request: WorkflowRequest) -> Dict[str, Any]:
    """
    Process interaction through LangGraph workflow.
    
    This endpoint runs the complete workflow:
    - Input processing
    - LLM extraction
    - Tool execution
    - Response generation
    """
    result = run_interaction_workflow(request.input)
    return result


@router.get("/health")
def health_check() -> Dict[str, str]:
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "interaction-workflow",
    }
