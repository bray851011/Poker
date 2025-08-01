#!/usr/bin/env python3
"""
Run script for Poker Quizlet FastAPI application
"""

import uvicorn
from poker_quizlet.main import app

if __name__ == "__main__":
    uvicorn.run(
        "poker_quizlet.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    ) 