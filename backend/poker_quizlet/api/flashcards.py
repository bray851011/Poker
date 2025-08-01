"""
Flashcards API routes
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel

from poker_quizlet.core.database import get_db
from poker_quizlet.models import Flashcard, FlashcardProgress, User
from poker_quizlet.api.auth import get_current_user

router = APIRouter()


class FlashcardResponse(BaseModel):
    id: int
    front_text: str
    back_text: str
    category: Optional[str]
    difficulty: str

    class Config:
        from_attributes = True


class FlashcardProgressResponse(BaseModel):
    id: int
    flashcard_id: int
    is_known: bool
    review_count: int
    last_reviewed: str

    class Config:
        from_attributes = True


class ProgressUpdate(BaseModel):
    flashcard_id: int
    is_known: bool


@router.get("/", response_model=List[FlashcardResponse])
async def get_flashcards(
    category: Optional[str] = None,
    difficulty: Optional[str] = None,
    limit: int = 20,
    db: Session = Depends(get_db)
):
    """Get flashcards with optional filtering"""
    query = db.query(Flashcard)
    
    if category:
        query = query.filter(Flashcard.category == category)
    
    if difficulty:
        query = query.filter(Flashcard.difficulty == difficulty)
    
    flashcards = query.limit(limit).all()
    return [FlashcardResponse.from_orm(flashcard) for flashcard in flashcards]


@router.get("/categories")
async def get_flashcard_categories(db: Session = Depends(get_db)):
    """Get all flashcard categories"""
    categories = db.query(Flashcard.category).distinct().all()
    return [category[0] for category in categories if category[0]]


@router.get("/progress", response_model=List[FlashcardProgressResponse])
async def get_user_progress(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get user's flashcard progress"""
    progress = db.query(FlashcardProgress).filter(
        FlashcardProgress.user_id == current_user.id
    ).all()
    
    return [FlashcardProgressResponse.from_orm(p) for p in progress]


@router.post("/progress")
async def update_progress(
    progress_update: ProgressUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update user's flashcard progress"""
    # Check if progress record exists
    progress = db.query(FlashcardProgress).filter(
        FlashcardProgress.user_id == current_user.id,
        FlashcardProgress.flashcard_id == progress_update.flashcard_id
    ).first()
    
    if progress:
        # Update existing progress
        progress.is_known = progress_update.is_known
        progress.review_count += 1
    else:
        # Create new progress record
        progress = FlashcardProgress(
            user_id=current_user.id,
            flashcard_id=progress_update.flashcard_id,
            is_known=progress_update.is_known,
            review_count=1
        )
        db.add(progress)
    
    db.commit()
    db.refresh(progress)
    
    return {"message": "Progress updated successfully"}


@router.get("/random", response_model=FlashcardResponse)
async def get_random_flashcard(
    category: Optional[str] = None,
    difficulty: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get a random flashcard for review"""
    from sqlalchemy import func
    
    query = db.query(Flashcard)
    
    if category:
        query = query.filter(Flashcard.category == category)
    
    if difficulty:
        query = query.filter(Flashcard.difficulty == difficulty)
    
    # Get a random flashcard
    flashcard = query.order_by(func.random()).first()
    
    if not flashcard:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No flashcards found with the specified criteria"
        )
    
    return FlashcardResponse.from_orm(flashcard)


@router.get("/stats")
async def get_flashcard_stats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get user's flashcard statistics"""
    from sqlalchemy import func
    
    # Total flashcards reviewed
    total_reviewed = db.query(FlashcardProgress).filter(
        FlashcardProgress.user_id == current_user.id
    ).count()
    
    # Known flashcards
    known_count = db.query(FlashcardProgress).filter(
        FlashcardProgress.user_id == current_user.id,
        FlashcardProgress.is_known == True
    ).count()
    
    # Total review count
    total_reviews = db.query(func.sum(FlashcardProgress.review_count)).filter(
        FlashcardProgress.user_id == current_user.id
    ).scalar() or 0
    
    return {
        "total_reviewed": total_reviewed,
        "known_count": known_count,
        "total_reviews": total_reviews,
        "known_percentage": (known_count / total_reviewed * 100) if total_reviewed > 0 else 0
    } 