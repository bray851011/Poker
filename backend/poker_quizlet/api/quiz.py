"""
Quiz API routes
"""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel
import json

from poker_quizlet.core.database import get_db
from poker_quizlet.models import QuizCategory, QuizQuestion, QuizResult, User
from poker_quizlet.api.auth import get_current_user

router = APIRouter()


class QuizCategoryResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    difficulty: str

    class Config:
        from_attributes = True


class QuizQuestionResponse(BaseModel):
    id: int
    question_text: str
    options: List[str]
    difficulty: str

    class Config:
        from_attributes = True


class QuizSubmission(BaseModel):
    category_id: int
    answers: dict  # question_id: answer
    time_taken: int


class QuizResultResponse(BaseModel):
    id: int
    category_id: int
    score: float
    total_questions: int
    correct_answers: int
    time_taken: int
    completed_at: str

    class Config:
        from_attributes = True


@router.get("/categories", response_model=List[QuizCategoryResponse])
async def get_quiz_categories(db: Session = Depends(get_db)):
    """Get all quiz categories"""
    categories = db.query(QuizCategory).all()
    return [QuizCategoryResponse.from_orm(category) for category in categories]


@router.get("/questions/{category_id}", response_model=List[QuizQuestionResponse])
async def get_quiz_questions(
    category_id: int,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """Get quiz questions for a specific category"""
    questions = db.query(QuizQuestion).filter(
        QuizQuestion.category_id == category_id
    ).limit(limit).all()
    
    # Parse options JSON for each question
    for question in questions:
        if question.options:
            question.options = json.loads(question.options)
        else:
            question.options = []
    
    return [QuizQuestionResponse.from_orm(question) for question in questions]


@router.post("/submit", response_model=QuizResultResponse)
async def submit_quiz(
    submission: QuizSubmission,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Submit quiz answers and get results"""
    # Get questions for the category
    questions = db.query(QuizQuestion).filter(
        QuizQuestion.category_id == submission.category_id
    ).all()
    
    correct_answers = 0
    total_questions = len(questions)
    
    # Check answers
    for question in questions:
        user_answer = submission.answers.get(str(question.id))
        if user_answer == question.correct_answer:
            correct_answers += 1
    
    # Calculate score
    score = (correct_answers / total_questions) * 100 if total_questions > 0 else 0
    
    # Save result
    quiz_result = QuizResult(
        user_id=current_user.id,
        category_id=submission.category_id,
        score=score,
        total_questions=total_questions,
        correct_answers=correct_answers,
        time_taken=submission.time_taken
    )
    
    db.add(quiz_result)
    db.commit()
    db.refresh(quiz_result)
    
    return QuizResultResponse.from_orm(quiz_result)


@router.get("/results", response_model=List[QuizResultResponse])
async def get_user_results(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get user's quiz results"""
    results = db.query(QuizResult).filter(
        QuizResult.user_id == current_user.id
    ).order_by(QuizResult.completed_at.desc()).all()
    
    return [QuizResultResponse.from_orm(result) for result in results]


@router.get("/results/{category_id}", response_model=List[QuizResultResponse])
async def get_user_results_by_category(
    category_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get user's quiz results for a specific category"""
    results = db.query(QuizResult).filter(
        QuizResult.user_id == current_user.id,
        QuizResult.category_id == category_id
    ).order_by(QuizResult.completed_at.desc()).all()
    
    return [QuizResultResponse.from_orm(result) for result in results] 