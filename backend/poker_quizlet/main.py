"""
Main FastAPI application for Poker Quizlet
"""

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from poker_quizlet.core.config import settings
from poker_quizlet.core.database import engine
from poker_quizlet.models import Base
from poker_quizlet.api import auth, quiz, flashcards

# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI(
    title="Poker Quizlet",
    description="A comprehensive poker learning application",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/static", StaticFiles(directory="poker_quizlet/static"), name="static")

# Templates
templates = Jinja2Templates(directory="poker_quizlet/templates")

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["authentication"])
app.include_router(quiz.router, prefix="/api/quiz", tags=["quiz"])
app.include_router(flashcards.router, prefix="/api/flashcards", tags=["flashcards"])


@app.get("/")
async def home(request: Request):
    """Home page"""
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/quiz")
async def quiz_page(request: Request):
    """Quiz page"""
    return templates.TemplateResponse("quiz.html", {"request": request})


@app.get("/flashcards")
async def flashcards_page(request: Request):
    """Flashcards page"""
    return templates.TemplateResponse("flashcards.html", {"request": request})


@app.get("/profile")
async def profile_page(request: Request):
    """Profile page"""
    return templates.TemplateResponse("profile.html", {"request": request})


if __name__ == "__main__":
    uvicorn.run(
        "poker_quizlet.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    ) 