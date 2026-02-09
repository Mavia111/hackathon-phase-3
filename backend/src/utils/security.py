import bcrypt
import secrets
from typing import Optional
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    """
    Hash a password using bcrypt.

    Args:
        password: Plain text password to hash

    Returns:
        Hashed password string
    """
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a plain password against a hashed password.

    Args:
        plain_password: Plain text password to verify
        hashed_password: Previously hashed password

    Returns:
        True if password matches, False otherwise
    """
    return pwd_context.verify(plain_password, hashed_password)

def create_secure_token(length: int = 32) -> str:
    """
    Create a cryptographically secure random token.

    Args:
        length: Length of the token in bytes (default: 32)

    Returns:
        Random hex string token
    """
    return secrets.token_hex(length)

def validate_password_strength(password: str) -> tuple[bool, str]:
    """
    Validate password strength according to security requirements.

    Args:
        password: Password to validate

    Returns:
        Tuple of (is_valid, error_message)
    """
    if len(password) < 8:
        return False, "Password must be at least 8 characters long"

    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password)

    if not has_upper:
        return False, "Password must contain at least one uppercase letter"
    if not has_lower:
        return False, "Password must contain at least one lowercase letter"
    if not has_digit:
        return False, "Password must contain at least one digit"
    if not has_special:
        return False, "Password must contain at least one special character"

    return True, "Password is valid"

def sanitize_sql_query(query: str) -> str:
    """
    Basic SQL injection prevention by sanitizing query strings.

    Args:
        query: Raw query string to sanitize

    Returns:
        Sanitized query string
    """
    # Remove potential SQL injection patterns
    suspicious_patterns = [
        "DROP ", "DELETE ", "UPDATE ", "INSERT ", "CREATE ", "ALTER ",
        "EXEC(", "EXEC ", "DECLARE", "UNION", "--", ";--", "/*", "*/"
    ]

    sanitized = query.upper()
    for pattern in suspicious_patterns:
        if pattern in sanitized:
            raise ValueError(f"Suspicious SQL pattern detected: {pattern}")

    return query

def validate_input_length(input_str: str, max_length: int = 1000) -> bool:
    """
    Validate that input string doesn't exceed maximum allowed length.

    Args:
        input_str: Input string to validate
        max_length: Maximum allowed length (default: 1000)

    Returns:
        True if valid, False otherwise
    """
    if input_str is None:
        return True  # None is acceptable
    return len(input_str) <= max_length

def is_valid_jwt(token: str, secret_key: str, algorithm: str = "HS256") -> bool:
    """
    Validate a JWT token without raising exceptions.

    Args:
        token: JWT token to validate
        secret_key: Secret key used to decode the token
        algorithm: Algorithm used to encode the token

    Returns:
        True if token is valid, False otherwise
    """
    try:
        payload = jwt.decode(token, secret_key, algorithms=[algorithm])
        return True
    except JWTError:
        return False

def generate_csrf_token() -> str:
    """
    Generate a CSRF token for cross-site request forgery protection.

    Returns:
        Random CSRF token
    """
    return secrets.token_urlsafe(32)

def validate_rate_limit(identifier: str, limit: int = 100, window: int = 3600) -> tuple[bool, int]:
    """
    Validate rate limiting for a given identifier.

    Note: This is a placeholder implementation. In a real system, you would
    store rate limit counters in Redis or a similar fast storage system.

    Args:
        identifier: Unique identifier for the rate limit (e.g., IP address, user ID)
        limit: Maximum requests allowed in the window
        window: Time window in seconds

    Returns:
        Tuple of (is_allowed, remaining_requests)
    """
    # This is a simplified implementation
    # In a production system, you would track actual request counts
    return True, limit  # Always allow for this simplified version