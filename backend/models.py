from pydantic import BaseModel, Field
from typing import List, Optional

class AnalyzeRequest(BaseModel):
    job_role: str = Field(..., description="Target job role, e.g., 'Data Scientist'")
    experience_level: Optional[str] = Field(default="junior")

class AnalyzeResponse(BaseModel):
    overview: str
    key_skills: List[str]
    recommended_resources: List[str]

class PlanRequest(BaseModel):
    job_role: str
    duration_weeks: int = 8
    experience_level: Optional[str] = "junior"

class PlanItem(BaseModel):
    week: int
    title: str
    tasks: List[str]

class PlanResponse(BaseModel):
    summary: str
    timeline: List[PlanItem]

class MasterKeyRequest(BaseModel):
    job_role: str

class Strategy(BaseModel):
    title: str
    content: str
    icon: Optional[str] = None

class MasterKeyResponse(BaseModel):
    strategies: List[Strategy]

class ChatRequest(BaseModel):
    message: str
    context: Optional[str] = None

class ChatResponse(BaseModel):
    reply: str

class MotivateRequest(BaseModel):
    tone: Optional[str] = "uplifting"

class MotivateResponse(BaseModel):
    quote: str
    author: Optional[str] = None
