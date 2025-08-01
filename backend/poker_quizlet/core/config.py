"""
Configuration settings for Poker Quizlet
"""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings"""
    
    # Database
    database_url: str = "sqlite:///./poker_quizlet.db"
    
    # Security
    secret_key: str = "your-secret-key-change-this-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # Application
    app_name: str = "Poker Quizlet"
    debug: bool = True
    
    class Config:
        env_file = ".env"


settings = Settings() 