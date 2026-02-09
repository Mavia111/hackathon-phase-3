from typing import Dict, Any, Optional
import re
from datetime import datetime

class ValidationError(Exception):
    """Custom exception for validation errors."""
    pass

def validate_user_id(user_id: str) -> bool:
    """
    Validate that the user_id is in a proper format.

    Args:
        user_id: The user ID to validate

    Returns:
        True if valid, raises ValidationError if invalid
    """
    if not user_id or not isinstance(user_id, str):
        raise ValidationError("User ID must be a non-empty string")

    # Basic validation - user_id should be alphanumeric with common separators
    if not re.match(r'^[a-zA-Z0-9_-]+$', user_id):
        raise ValidationError("User ID contains invalid characters")

    # Length validation
    if len(user_id) < 1 or len(user_id) > 100:
        raise ValidationError("User ID must be between 1 and 100 characters")

    return True

def validate_task_title(title: str) -> bool:
    """
    Validate that the task title is in a proper format.

    Args:
        title: The task title to validate

    Returns:
        True if valid, raises ValidationError if invalid
    """
    if not title or not isinstance(title, str):
        raise ValidationError("Task title must be a non-empty string")

    # Length validation
    if len(title) < 1 or len(title) > 255:
        raise ValidationError("Task title must be between 1 and 255 characters")

    return True

def validate_task_status(status: str) -> bool:
    """
    Validate that the task status is one of the allowed values.

    Args:
        status: The task status to validate

    Returns:
        True if valid, raises ValidationError if invalid
    """
    if not status or not isinstance(status, str):
        raise ValidationError("Task status must be a non-empty string")

    valid_statuses = ['pending', 'in_progress', 'completed']
    if status not in valid_statuses:
        raise ValidationError(f"Task status must be one of {valid_statuses}")

    return True

def validate_task_priority(priority: str) -> bool:
    """
    Validate that the task priority is one of the allowed values.

    Args:
        priority: The task priority to validate

    Returns:
        True if valid, raises ValidationError if invalid
    """
    if not priority or not isinstance(priority, str):
        raise ValidationError("Task priority must be a non-empty string")

    valid_priorities = ['low', 'medium', 'high', 'urgent']
    if priority not in valid_priorities:
        raise ValidationError(f"Task priority must be one of {valid_priorities}")

    return True

def validate_datetime_format(dt_str: str) -> bool:
    """
    Validate that the datetime string is in ISO format.

    Args:
        dt_str: The datetime string to validate

    Returns:
        True if valid, raises ValidationError if invalid
    """
    if not dt_str or not isinstance(dt_str, str):
        return True  # Optional field, so None/empty is OK

    try:
        # Attempt to parse the datetime string in ISO format
        datetime.fromisoformat(dt_str.replace('Z', '+00:00'))
        return True
    except ValueError:
        raise ValidationError("Datetime must be in ISO format (YYYY-MM-DDTHH:MM:SS[.ffffff][Z or [±]HH[:]MM])")

def validate_role(role: str) -> bool:
    """
    Validate that the role is either 'user' or 'assistant'.

    Args:
        role: The role to validate

    Returns:
        True if valid, raises ValidationError if invalid
    """
    if not role or not isinstance(role, str):
        raise ValidationError("Role must be a non-empty string")

    valid_roles = ['user', 'assistant']
    if role not in valid_roles:
        raise ValidationError(f"Role must be one of {valid_roles}")

    return True

def validate_conversation_id(conversation_id: int) -> bool:
    """
    Validate that the conversation ID is a positive integer.

    Args:
        conversation_id: The conversation ID to validate

    Returns:
        True if valid, raises ValidationError if invalid
    """
    if conversation_id is None or not isinstance(conversation_id, int) or conversation_id <= 0:
        raise ValidationError("Conversation ID must be a positive integer")

    return True

def validate_task_id(task_id: int) -> bool:
    """
    Validate that the task ID is a positive integer.

    Args:
        task_id: The task ID to validate

    Returns:
        True if valid, raises ValidationError if invalid
    """
    if task_id is None or not isinstance(task_id, int) or task_id <= 0:
        raise ValidationError("Task ID must be a positive integer")

    return True

def validate_message_content(content: str) -> bool:
    """
    Validate that the message content is in a proper format.

    Args:
        content: The message content to validate

    Returns:
        True if valid, raises ValidationError if invalid
    """
    if not content or not isinstance(content, str):
        raise ValidationError("Message content must be a non-empty string")

    # Length validation
    if len(content) < 1 or len(content) > 10000:  # Arbitrary max length
        raise ValidationError("Message content must be between 1 and 10000 characters")

    return True

def sanitize_input(text: str) -> str:
    """
    Sanitize user input by removing potentially dangerous characters/sequences.

    Args:
        text: The input text to sanitize

    Returns:
        Sanitized text
    """
    if not text:
        return text

    # Remove null bytes
    text = text.replace('\x00', '')

    # Remove control characters except common whitespace
    sanitized = ''.join(char for char in text if ord(char) >= 32 or char in '\t\n\r')

    return sanitized

def validate_and_sanitize_user_input(input_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Validate and sanitize a dictionary of user input.

    Args:
        input_data: Dictionary containing user input to validate and sanitize

    Returns:
        Dictionary with validated and sanitized input
    """
    validated_data = {}

    for key, value in input_data.items():
        if value is None:
            validated_data[key] = value
            continue

        if key == 'user_id':
            validate_user_id(value)
            validated_data[key] = sanitize_input(str(value))
        elif key == 'title':
            validate_task_title(value)
            validated_data[key] = sanitize_input(str(value))
        elif key == 'status':
            validate_task_status(value)
            validated_data[key] = value  # Already validated as one of allowed values
        elif key == 'priority':
            validate_task_priority(value)
            validated_data[key] = value  # Already validated as one of allowed values
        elif key == 'due_date':
            validate_datetime_format(value)
            validated_data[key] = value  # Already validated as ISO format
        elif key == 'role':
            validate_role(value)
            validated_data[key] = value  # Already validated as one of allowed values
        elif key == 'conversation_id':
            validate_conversation_id(int(value))
            validated_data[key] = int(value)
        elif key == 'task_id':
            validate_task_id(int(value))
            validated_data[key] = int(value)
        elif key == 'content':
            validate_message_content(value)
            validated_data[key] = sanitize_input(str(value))
        elif key in ['description']:  # Optional text fields
            if value:
                validated_data[key] = sanitize_input(str(value))
            else:
                validated_data[key] = value
        else:
            # For other fields, just sanitize if it's a string
            if isinstance(value, str):
                validated_data[key] = sanitize_input(value)
            else:
                validated_data[key] = value

    return validated_data