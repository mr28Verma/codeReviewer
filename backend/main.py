
import os
import logging

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from agent import AiAgent

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="AI Code Analyzer",
    description="AI-powered code authorship analysis",
    version="1.0"
)

# Allow local development and deployed frontend
allowed_origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

vercel_url = os.getenv("FRONTEND_URL")

if vercel_url:
    allowed_origins.append(vercel_url.rstrip("/"))

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Initialize AI agent
agent = AiAgent()


class CodeRequest(BaseModel):
    code: str


@app.get("/")
def home():
    return {
        "message": "Welcome to AI Agent"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/analyze")
def analyze_code(request: CodeRequest):

    if not request.code.strip():
        raise HTTPException(
            status_code=400,
            detail="Please provide code to analyze."
        )

    try:
        logger.info("Starting code analysis")

        report = agent.analyze(request.code)

        logger.info("Code analysis completed")

        return report

    except Exception:
        logger.exception("Code analysis failed")

        raise HTTPException(
            status_code=500,
            detail="Code analysis failed. Check Render logs for details."
        )
