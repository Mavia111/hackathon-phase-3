import jwt
from datetime import datetime, timedelta
from typing import Optional
from fastapi import HTTPException, status
from backend.src.config.settings import settings
from backend.src.utils.security import validate_input_length, sanitize_sql_query

SECRET_KEY = settings.JWT_SECRET_KEY
ALGORITHM = settings.JWT_ALGORITHM
ACCESS_TOKEN_EXPIRE_MINUTES = settings.ACCESS_TOKEN_EXPIRE_MINUTES

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """
    Create a JWT access token with the given data.

    Args:
        data: Dictionary containing the claims to include in the token
        expires_delta: Optional timedelta for token expiration

    Returns:
        Encoded JWT token as string
    """
    # Validate input data
    if not data or not isinstance(data, dict):
        raise ValueError("Token data must be a non-empty dictionary")

    # Validate user_id if present
    user_id = data.get("user_id")
    if user_id:
        if not validate_input_length(str(user_id), max_length=100):
            raise ValueError("User ID exceeds maximum allowed length")

    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)

    to_encode.update({"exp": expire, "iat": datetime.utcnow()})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def verify_token(token: str) -> dict:
    """
    Verify a JWT token and return the payload. Handles both real JWT tokens and mock tokens for development.

    Args:
        token: JWT token to verify or mock token for development

    Returns:
        Decoded token payload as dictionary

    Raises:
        HTTPException: If token is invalid or expired
    """
    # Check if this is a mock token (for development/demo purposes)
    if token.startswith('mock-token-'):
        # Extract a portion of the mock token to create a user_id
        # Format: mock-token-1234567890-abcdeftoken
        import re
        match = re.match(r'^mock-token-(\d+)-', token)
        if match:
            user_id = f"user-{match.group(1)[:10]}"  # Take first 10 digits
        else:
            user_id = f"user-{hash(token) % 10000000000}"  # Fallback to hash

        # Return a mock payload with the user_id
        return {"user_id": user_id, "exp": datetime.utcnow() + timedelta(hours=24), "iat": datetime.utcnow()}

    try:
        # Basic validation of token format
        if not token or not isinstance(token, str) or len(token) > 10000:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token format",
                headers={"WWW-Authenticate": "Bearer"},
            )

        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired",
            headers={"WWW-Authenticate": "Bearer"},
        )
    except jwt.JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

def get_current_user_id(token: str) -> str:
    """
    Extract user_id from the JWT token.

    Args:
        token: JWT token containing user_id claim

    Returns:
        User ID as string

    Raises:
        HTTPException: If user_id is not in token or token is invalid
    """
    payload = verify_token(token)
    user_id: str = payload.get("user_id")
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user_id

def validate_user_access(requested_user_id: str, token_user_id: str) -> bool:
    """
    Validate that the user has access to the requested resource.

    This function enforces user isolation by ensuring that a user can only
    access resources that belong to them.

    Args:
        requested_user_id: The user ID of the requested resource
        token_user_id: The user ID from the authentication token

    Returns:
        True if the user has access, False otherwise
    """
    # Validate input lengths
    if not validate_input_length(requested_user_id, 100) or not validate_input_length(token_user_id, 100):
        raise ValueError("User ID exceeds maximum allowed length")

    return requested_user_id == token_user_id

def check_user_isolation_violation(current_user_id: str, target_user_id: str) -> bool:
    """
    Check if there's a potential user isolation violation.

    Args:
        current_user_id: The ID of the currently authenticated user
        target_user_id: The ID of the user whose resources are being accessed

    Returns:
        True if there's a violation, False otherwise
    """
    # Validate input lengths
    if not validate_input_length(current_user_id, 100) or not validate_input_length(target_user_id, 100):
        raise ValueError("User ID exceeds maximum allowed length")

    return current_user_id != target_user_id

def sanitize_db_query(query: str) -> str:
    """
    Sanitize database query to prevent SQL injection.

    Args:
        query: Raw database query string

    Returns:
        Sanitized query string
    """
    return sanitize_sql_query(query)