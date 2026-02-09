from fastapi import Request, HTTPException, status
from fastapi.security.utils import get_authorization_scheme_param
from backend.src.services.auth_service import verify_token
import re

async def auth_middleware(request: Request, call_next):
    """
    Authentication middleware that validates JWT tokens for protected routes.

    This middleware:
    1. Checks for Authorization header with Bearer token
    2. Verifies the JWT token
    3. Validates that the user_id in token matches the user_id in the route path
    4. Adds user_id to request state for downstream handlers
    """

    # Define public routes that don't require authentication
    public_routes = ["/health", "/docs", "/redoc", "/openapi.json"]

    # Skip authentication for public routes
    if any(request.url.path.startswith(route) for route in public_routes):
        response = await call_next(request)
        return response

    # Skip authentication for OPTIONS requests (preflight requests)
    if request.method == "OPTIONS":
        response = await call_next(request)
        return response

    # Extract Authorization header
    authorization = request.headers.get("Authorization")
    if not authorization:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Parse the authorization header
    scheme, credentials = get_authorization_scheme_param(authorization)
    if scheme.lower() != "bearer":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication scheme",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if not credentials:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="No credentials provided",
            headers={"WWW-Authenticate": "Bearer"},
        )

    try:
        # Verify the token and get payload
        payload = verify_token(credentials)
        user_id_from_token = payload.get("user_id")

        # Extract user_id from the path if it exists
        path_user_id = request.path_params.get("user_id")

        # Validate that token user_id matches path user_id (for user-specific routes)
        if path_user_id and user_id_from_token != path_user_id:
            # Log security event
            from backend.src.utils.logging import log_security_event
            log_security_event(
                event_type="UNAUTHORIZED_USER_ACCESS_ATTEMPT",
                user_id=user_id_from_token,
                details={
                    "requested_user_id": path_user_id,
                    "token_user_id": user_id_from_token,
                    "path": request.url.path
                }
            )
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied: Token user_id does not match requested user_id",
            )

        # Add user info to request state
        request.state.user_id = user_id_from_token

    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Could not validate credentials: {str(e)}",
            headers={"WWW-Authenticate": "Bearer"},
        )

    response = await call_next(request)
    return response