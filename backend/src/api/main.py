from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.src.config.settings import settings
from backend.src.api.routes import chat
from backend.src.api.middleware.auth_middleware import auth_middleware
from backend.src.utils.error_handlers import setup_error_handlers
from backend.src.utils.logging import setup_logging

def create_app():
    """Create and configure the FastAPI application."""

    # Setup logging
    setup_logging()

    app = FastAPI(
        title=settings.APP_NAME,
        description="AI-Powered Task Chatbot API",
        version="1.0.0",
        debug=settings.DEBUG
    )

    # Add CORS middleware FIRST (before other middlewares)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # Configure this properly for production
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Add authentication middleware (after CORS but before error handlers)
    app.middleware("http")(auth_middleware)

    # Setup error handlers
    setup_error_handlers(app)

    # Include API routes
    app.include_router(chat.router, prefix="/api/{user_id}", tags=["chat"])

    @app.get("/health")
    def health_check():
        return {"status": "healthy", "service": "AI Task Chatbot Backend"}

    return app

app = create_app()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)