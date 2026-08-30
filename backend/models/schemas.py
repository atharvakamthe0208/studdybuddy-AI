from typing import List, Optional

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    query: str = Field(..., description="The student's natural-language request.")


class ChatResponse(BaseModel):
    success: bool
    query: str
    selected_agents: List[str]
    activity: List[str]
    response: str


class ErrorResponse(BaseModel):
    success: bool = False
    error: str
