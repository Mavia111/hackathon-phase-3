"""
Hugging Face Space for AI Task Chatbot Backend

This file serves as the entry point for the Hugging Face Space deployment.
It creates a FastAPI backend for the AI Task Chatbot.
"""

import os
from fastapi import FastAPI
from backend.src.api.main import create_app
from backend.src.config.settings import settings

# Set environment variables for Hugging Face Space
if not os.getenv("NEON_DB_URL"):
    os.environ["NEON_DB_URL"] = os.getenv("DATABASE_URL", "")
if not os.getenv("OPENAI_API_KEY"):
    os.environ["OPENAI_API_KEY"] = os.getenv("HUGGINGFACE_OPENAI_API_KEY", "")
if not os.getenv("HF_ACCESS_TOKEN"):
    os.environ["HF_ACCESS_TOKEN"] = os.getenv("HUGGINGFACE_HF_ACCESS_TOKEN", "")
if not os.getenv("BETTER_AUTH_SECRET"):
    os.environ["BETTER_AUTH_SECRET"] = os.getenv("HUGGINGFACE_BETTER_AUTH_SECRET", "fallback-secret-for-space")

# Create the FastAPI app
app = create_app()

# Add a simple root endpoint
@app.get("/")
def read_root():
    return {
        "message": "AI Task Chatbot Backend is running",
        "status": "healthy",
        "endpoints": {
            "health": "/health",
            "chat": "/api/{user_id}/chat"
        }
    }

# For Hugging Face Spaces, we just need to expose the app object
# The platform will handle the server configuration