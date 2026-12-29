from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from backend.agent import AiAgent

app = FastAPI(
    title="AI Code Analyzer",
    description="AI-powerd code authorship analysis",
    version="1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

agent = AiAgent()

class CodeRequest(BaseModel):
    code: str

@app.get("/")
def home():
    return{
        "message": "Welcome to AI Agent"
    }

@app.post("/analyze")
def analyze_code(request: CodeRequest):

    report = agent.analyze(request.code)

    return report