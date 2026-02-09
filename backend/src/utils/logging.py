import logging
from datetime import datetime
from typing import Dict, Any, Optional
import json
import os

# Configure logging
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()
LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'

def setup_logging():
    """
    Set up the logging configuration for the application.

    Configures both console and file logging based on environment settings.
    """
    # Create logs directory if it doesn't exist
    os.makedirs("logs", exist_ok=True)

    # Configure root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, LOG_LEVEL))

    # Clear any existing handlers
    root_logger.handlers.clear()

    # Create formatter
    formatter = logging.Formatter(LOG_FORMAT)

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(getattr(logging, LOG_LEVEL))
    console_handler.setFormatter(formatter)

    # File handler
    file_handler = logging.FileHandler(f"logs/app_{datetime.now().strftime('%Y%m%d')}.log")
    file_handler.setLevel(getattr(logging, LOG_LEVEL))
    file_handler.setFormatter(formatter)

    # Add handlers to root logger
    root_logger.addHandler(console_handler)
    root_logger.addHandler(file_handler)

    return root_logger

def get_logger(name: str) -> logging.Logger:
    """
    Get a logger instance with the specified name.

    Args:
        name: Name of the logger

    Returns:
        Logger instance
    """
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, LOG_LEVEL))
    return logger

def log_api_call(endpoint: str, method: str, user_id: Optional[str] = None,
                success: bool = True, duration: Optional[float] = None,
                details: Optional[Dict[str, Any]] = None):
    """
    Log an API call with relevant information.

    Args:
        endpoint: The API endpoint that was called
        method: The HTTP method used (GET, POST, etc.)
        user_id: The ID of the user making the call (if available)
        success: Whether the call was successful
        duration: Duration of the API call in seconds (if available)
        details: Optional additional details about the call
    """
    logger = get_logger("api")

    status = "SUCCESS" if success else "FAILED"
    user_info = f" | user_id={user_id}" if user_id else ""
    duration_info = f" | duration={duration:.3f}s" if duration is not None else ""

    extra_info = ""
    if details:
        extra_info = f" | details={json.dumps(details)}"

    logger.info(f"API CALL: {method} {endpoint} [{status}]{user_info}{duration_info}{extra_info}")

def log_database_operation(operation: str, table: str, user_id: Optional[str] = None,
                         success: bool = True, duration: Optional[float] = None,
                         record_count: Optional[int] = None):
    """
    Log a database operation with relevant information.

    Args:
        operation: The type of operation (SELECT, INSERT, UPDATE, DELETE)
        table: The table affected by the operation
        user_id: The ID of the user triggering the operation (if applicable)
        success: Whether the operation was successful
        duration: Duration of the operation in seconds (if available)
        record_count: Number of records affected (if applicable)
    """
    logger = get_logger("database")

    status = "SUCCESS" if success else "FAILED"
    user_info = f" | user_id={user_id}" if user_id else ""
    duration_info = f" | duration={duration:.3f}s" if duration is not None else ""
    count_info = f" | records={record_count}" if record_count is not None else ""

    logger.info(f"DB OPERATION: {operation} {table} [{status}]{user_info}{duration_info}{count_info}")

def log_ai_interaction(user_message: str, ai_response: str, user_id: str,
                     conversation_id: int, tools_used: Optional[list] = None,
                     confidence_score: Optional[float] = None):
    """
    Log an AI interaction with relevant information.

    Args:
        user_message: The message from the user
        ai_response: The response from the AI
        user_id: The ID of the user
        conversation_id: The ID of the conversation
        tools_used: List of tools used by the AI (if any)
        confidence_score: Confidence score of the AI response (if available)
    """
    logger = get_logger("ai")

    tools_info = f" | tools={tools_used}" if tools_used else ""
    confidence_info = f" | confidence={confidence_score:.2f}" if confidence_score is not None else ""

    logger.info(f"AI INTERACTION: user_id={user_id} | conv_id={conversation_id}{tools_info}{confidence_info}")
    logger.debug(f"  User: {user_message[:100]}{'...' if len(user_message) > 100 else ''}")
    logger.debug(f"  AI: {ai_response[:100]}{'...' if len(ai_response) > 100 else ''}")

def log_error(error_msg: str, error_type: str = "GENERAL",
              context: Optional[Dict[str, Any]] = None, user_id: Optional[str] = None):
    """
    Log an error with context information.

    Args:
        error_msg: The error message
        error_type: Type of error (e.g., VALIDATION, AUTHENTICATION, DATABASE)
        context: Optional context information about the error
        user_id: The ID of the user related to the error (if applicable)
    """
    logger = get_logger("error")

    user_info = f" | user_id={user_id}" if user_id else ""
    context_info = f" | context={json.dumps(context)}" if context else ""

    logger.error(f"ERROR [{error_type}]: {error_msg}{user_info}{context_info}")

def log_security_event(event_type: str, user_id: Optional[str] = None,
                     ip_address: Optional[str] = None,
                     details: Optional[Dict[str, Any]] = None):
    """
    Log a security-related event.

    Args:
        event_type: Type of security event (e.g., LOGIN_ATTEMPT, UNAUTHORIZED_ACCESS)
        user_id: The ID of the user involved (if applicable)
        ip_address: IP address of the request (if available)
        details: Optional additional details about the event
    """
    logger = get_logger("security")

    user_info = f" | user_id={user_id}" if user_id else ""
    ip_info = f" | ip={ip_address}" if ip_address else ""
    details_info = f" | details={json.dumps(details)}" if details else ""

    logger.warning(f"SECURITY EVENT [{event_type}]:{user_info}{ip_info}{details_info}")

def log_user_action(action: str, user_id: str, resource: Optional[str] = None,
                   details: Optional[Dict[str, Any]] = None):
    """
    Log a user action for audit purposes.

    Args:
        action: The action taken by the user (e.g., CREATE_TASK, VIEW_TASK)
        user_id: The ID of the user performing the action
        resource: The resource affected by the action (if applicable)
        details: Optional additional details about the action
    """
    logger = get_logger("audit")

    resource_info = f" | resource={resource}" if resource else ""
    details_info = f" | details={json.dumps(details)}" if details else ""

    timestamp = datetime.now().isoformat()
    logger.info(f"AUDIT [{timestamp}]: user_id={user_id} | action={action}{resource_info}{details_info}")