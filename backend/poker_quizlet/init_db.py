"""
Database initialization script for Poker Quizlet
"""

import asyncio
from sqlalchemy.orm import Session
from poker_quizlet.core.database import SessionLocal, engine
from poker_quizlet.models import Base
from poker_quizlet.quiz_data import populate_database


def init_db():
    """Initialize the database with tables and sample data"""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    
    print("Populating database with quiz data...")
    db = SessionLocal()
    try:
        populate_database(db)
        print("Database initialization completed successfully!")
    except Exception as e:
        print(f"Error initializing database: {e}")
    finally:
        db.close()


if __name__ == "__main__":
    init_db() 