"""
Utils package for the AI Task Chatbot backend.

Contains utility functions for error handling, logging, validation, and other common operations.
"""

from .error_handlers import *
from .logging import *
from .validation import *

__all__ = [
    # Error handling utilities
    'setup_error_handlers',
    'global_exception_handler',
    'validation_exception_handler',
    'log_api_call',
    'log_error',

    # Logging utilities
    'setup_logging',
    'get_logger',
    'log_api_call',
    'log_database_operation',
    'log_ai_interaction',
    'log_error',
    'log_security_event',
    'log_user_action',

    # Validation utilities
    'ValidationError',
    'validate_user_id',
    'validate_task_title',
    'validate_task_status',
    'validate_task_priority',
    'validate_datetime_format',
    'validate_role',
    'validate_conversation_id',
    'validate_task_id',
    'validate_message_content',
    'sanitize_input',
    'validate_and_sanitize_user_input',
]