from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from agent import run_agent, clear_session
from models.llm_config import get_llm
from rag_engine import initialize_rag
import time
from dotenv import load_dotenv
import os

load_dotenv()

# Initialize RAG (optional, but good to check)
try:
    initialize_rag()
except Exception as e:
    print(f"⚠️ RAG disabled: {e}")

# Initialize LLM (for health check)
try:
    llm = get_llm()
    print("✅ Groq LLM initialized")
except Exception as e:
    print(f"❌ LLM Error: {e}")
    llm = None

# ============================================================
# FastAPI App
# ============================================================
app = FastAPI(
    title="AI Customer Support Assistant (Phase 2)",
    description="Full AI support agent with intent detection, tools, and RAG",
    version="2.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================
# Models
# ============================================================
class ChatRequest(BaseModel):
    message: str
    session_id: str = "default"

class ChatResponse(BaseModel):
    response: str
    session_id: str
    intent: Optional[str] = None
    response_time: float

class HealthResponse(BaseModel):
    status: str
    provider: str
    model: str
    rag_status: str
    message: str

# ============================================================
# Endpoints
# ============================================================
@app.get("/")
def root():
    return {
        "status": "running",
        "service": "AI Customer Support Assistant (Phase 2)",
        "version": "2.0.0",
        "features": [
            "Intent detection (greeting, order, return, complaint, FAQ, escalate)",
            "Mocked tools (order lookup, ticket, escalation)",
            "RAG for FAQ knowledge base",
            "Conversation memory",
        ],
        "endpoints": {
            "home": "/",
            "health": "/health",
            "chat": "/chat",
            "clear_session": "/chat/{session_id} (DELETE)",
            "docs": "/docs",
        },
    }

@app.get("/health", response_model=HealthResponse)
def health_check():
    rag_status = "enabled"
    try:
        initialize_rag()
    except:
        rag_status = "disabled"

    if llm is None:
        return HealthResponse(
            status="unhealthy",
            provider="Groq",
            model="none",
            rag_status=rag_status,
            message="LLM not initialized. Check GROQ_API_KEY in .env",
        )

    try:
        test = llm.invoke("Say OK")
        return HealthResponse(
            status="healthy",
            provider="Groq",
            model=os.getenv("GROQ_MODEL", "unknown"),
            rag_status=rag_status,
            message=f"LLM responding: {test.content.strip()}",
        )
    except Exception as e:
        return HealthResponse(
            status="unhealthy",
            provider="Groq",
            model=os.getenv("GROQ_MODEL", "unknown"),
            rag_status=rag_status,
            message=str(e),
        )

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty.")

    start_time = time.time()
    response = run_agent(request.message, request.session_id)
    response_time = round(time.time() - start_time, 2)

    return ChatResponse(
        response=response,
        session_id=request.session_id,
        intent=None,  # Intent is logged internally
        response_time=response_time,
    )

@app.delete("/chat/{session_id}")
def delete_session(session_id: str):
    clear_session(session_id)
    return {"message": f"Session {session_id} cleared."}

# ============================================================
# Run Server
# ============================================================
if __name__ == "__main__":
    import uvicorn
    print("\n" + "=" * 60)
    print("🤖 AI Customer Support Assistant - Phase 2")
    print("📡 Server: http://localhost:8000")
    print("📖 Docs:   http://localhost:8000/docs")
    print("❤️ Health: http://localhost:8000/health")
    print("=" * 60 + "\n")
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)