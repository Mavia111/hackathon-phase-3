from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse
from typing import Dict, Any
import traceback
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def global_exception_handler(request: Request, exc: Exception):
    """
    Global exception handler for the application.

    This function catches all unhandled exceptions and returns a proper error response.

    Args:
        request: The incoming request that caused the exception
        exc: The exception that was raised

    Returns:
        JSONResponse with error details
    """
    logger.error(f"Unhandled exception: {exc}\nTraceback: {traceback.format_exc()}")

    # Log the error with context
    error_context = {
        "url": str(request.url),
        "method": request.method,
        "headers": dict(request.headers),
    }
    logger.error(f"Error context: {error_context}")

    # Return appropriate error response
    return JSONResponse(
        status_code=500,
        content={
            "detail": "Internal server error",
            "message": "An unexpected error occurred. Please try again later."
        }
    )

async def validation_exception_handler(request: Request, exc: HTTPException):
    """
    Handler for validation exceptions.

    Args:
        request: The incoming request that caused the validation error
        exc: The HTTPException that was raised

    Returns:
        JSONResponse with validation error details
    """
    logger.warning(f"Validation error: {exc.detail}")

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "detail": exc.detail,
            "message": "Request validation failed"
        }
    )

def setup_error_handlers(app):
    """
    Register error handlers with the FastAPI application.

    Args:
        app: The FastAPI application instance
    """
    @app.exception_handler(Exception)
    async def handle_exception(request: Request, exc: Exception):
        return await global_exception_handler(request, exc)

    @app.exception_handler(HTTPException)
    async def handle_http_exception(request: Request, exc: HTTPException):
        return await validation_exception_handler(request, exc)

def log_api_call(endpoint: str, user_id: str = None, success: bool = True):
    """
    Log an API call with relevant information.

    Args:
        endpoint: The API endpoint that was called
        user_id: The ID of the user making the call (if available)
        success: Whether the call was successful
    """
    status = "SUCCESS" if success else "FAILED"
    user_info = f"user_id={user_id}" if user_id else "anonymous"
    logger.info(f"API CALL: {endpoint} [{user_info}] - {status}")

def log_error(message: str, context: Dict[str, Any] = None):
    """
    Log an error with optional context.

    Args:
        message: The error message to log
        context: Optional dictionary with additional context information
    """
    if context:
        logger.error(f"{message} | Context: {context}")
    else:
        logger.error(message)