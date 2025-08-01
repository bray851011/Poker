"""
Database models for Poker Quizlet
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, ForeignKey, Float
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from poker_quizlet.core.database import Base


class User(Base):
    """User model"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    quiz_results = relationship("QuizResult", back_populates="user")
    flashcard_progress = relationship("FlashcardProgress", back_populates="user")


class QuizCategory(Base):
    """Quiz category model"""
    __tablename__ = "quiz_categories"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    difficulty = Column(String(20), default="medium")  # easy, medium, hard
    
    # Relationships
    questions = relationship("QuizQuestion", back_populates="category")


class QuizQuestion(Base):
    """Quiz question model"""
    __tablename__ = "quiz_questions"
    
    id = Column(Integer, primary_key=True, index=True)
    category_id = Column(Integer, ForeignKey("quiz_categories.id"))
    question_text = Column(Text, nullable=False)
    correct_answer = Column(String(255), nullable=False)
    options = Column(Text)  # JSON string of answer options
    explanation = Column(Text)
    difficulty = Column(String(20), default="medium")
    
    # Relationships
    category = relationship("QuizCategory", back_populates="questions")


class QuizResult(Base):
    """Quiz result model"""
    __tablename__ = "quiz_results"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    category_id = Column(Integer, ForeignKey("quiz_categories.id"))
    score = Column(Float, nullable=False)
    total_questions = Column(Integer, nullable=False)
    correct_answers = Column(Integer, nullable=False)
    time_taken = Column(Integer)  # in seconds
    completed_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    user = relationship("User", back_populates="quiz_results")


class Flashcard(Base):
    """Flashcard model"""
    __tablename__ = "flashcards"
    
    id = Column(Integer, primary_key=True, index=True)
    front_text = Column(Text, nullable=False)
    back_text = Column(Text, nullable=False)
    category = Column(String(100))
    difficulty = Column(String(20), default="medium")
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class FlashcardProgress(Base):
    """Flashcard progress model"""
    __tablename__ = "flashcard_progress"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    flashcard_id = Column(Integer, ForeignKey("flashcards.id"))
    is_known = Column(Boolean, default=False)
    review_count = Column(Integer, default=0)
    last_reviewed = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    user = relationship("User", back_populates="flashcard_progress") 