import os
from typing import List
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

try:
    # When running as a package (e.g., uvicorn backend.app:app)
    from .models import (
        AnalyzeRequest, AnalyzeResponse,
        PlanRequest, PlanResponse,
        MasterKeyRequest, MasterKeyResponse,
        ChatRequest, ChatResponse,
        MotivateRequest, MotivateResponse,
    )
    from .services.analyzer import analyze_job_role
    from .services.planner import generate_plan
    from .services.masterkey import interview_strategies
    from .services.chat import chat_reply
    from .services.motivate import get_quote
except ImportError:
    # When running as a module (e.g., uvicorn app:app inside backend/ container)
    from models import (
        AnalyzeRequest, AnalyzeResponse,
        PlanRequest, PlanResponse,
        MasterKeyRequest, MasterKeyResponse,
        ChatRequest, ChatResponse,
        MotivateRequest, MotivateResponse,
    )
    from services.analyzer import analyze_job_role
    from services.planner import generate_plan
    from services.masterkey import interview_strategies
    from services.chat import chat_reply
    from services.motivate import get_quote

load_dotenv()

app = FastAPI(title="Job Guidance API", version="1.0.0")

origins_env = os.getenv("ALLOWED_ORIGINS", "*")
allowed_origins: List[str] = [o.strip() for o in origins_env.split(",") if o.strip()] or ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "ok", "service": "Job Guidance API"}

@app.post("/analyze", response_model=AnalyzeResponse)
async def analyze(req: AnalyzeRequest):
    overview, key_skills, resources = analyze_job_role(req.job_role, req.experience_level or "junior")
    return AnalyzeResponse(overview=overview, key_skills=key_skills, recommended_resources=resources)

@app.post("/plan", response_model=PlanResponse)
async def plan(req: PlanRequest):
    summary, timeline = generate_plan(req.job_role, req.duration_weeks, req.experience_level or "junior")
    return PlanResponse(summary=summary, timeline=timeline)

@app.post("/masterkey", response_model=MasterKeyResponse)
async def masterkey(req: MasterKeyRequest):
    strategies = interview_strategies(req.job_role)
    return MasterKeyResponse(strategies=strategies)

@app.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    reply = chat_reply(req.message, req.context)
    return ChatResponse(reply=reply)

@app.post("/motivate", response_model=MotivateResponse)
async def motivate(req: MotivateRequest):
    quote, author = get_quote(req.tone)
    return MotivateResponse(quote=quote, author=author)

# Entry for uvicorn: uvicorn backend.app:app --reload
