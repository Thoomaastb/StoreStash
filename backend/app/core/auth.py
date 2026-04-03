"""
StoreStash — Auth Dependencies
FastAPI dependencies for authentication and authorization.
"""

from typing import Optional
from fastapi import Depends, HTTPException, Request, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import get_settings
from app.core.database import get_db
from app.services.auth_service import (
    AuthContext,
    validate_session,
    validate_api_key,
    validate_kiosk_token,
    get_user_count,
)

settings = get_settings()

COOKIE_NAME = "storestash_session"


async def get_current_auth(
    request: Request,
    db: AsyncSession = Depends(get_db),
) -> AuthContext:
    """
    Resolve authentication from Cookie or Authorization header.
    Returns AuthContext with user, role, permissions, and auth_type.
    
    Raises 401 if not authenticated (when auth is enabled).
    """
    # If auth is disabled, return a permissive context
    if not settings.auth_enabled:
        return AuthContext(
            user_id=None,
            username="anonymous",
            role="admin",
            permissions=["read", "consume", "add_stock", "create_product", "edit",
                         "scan", "manage_users", "manage_keys", "manage_kiosk", "admin"],
            auth_type="none",
        )

    # 1. Check session cookie
    session_token = request.cookies.get(COOKIE_NAME)
    if session_token:
        ctx = await validate_session(db, session_token)
        if ctx:
            return ctx

    # 2. Check Authorization header (API key or Kiosk token)
    auth_header = request.headers.get("Authorization")
    if auth_header and auth_header.startswith("Bearer "):
        token = auth_header[7:]
        if token.startswith("ss_"):
            ctx = await validate_api_key(db, token)
            if ctx:
                return ctx
        else:
            ctx = await validate_kiosk_token(db, token)
            if ctx:
                return ctx

    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Authentication required",
    )


async def require_role(*roles: str):
    """Factory for role-checking dependencies."""
    async def checker(auth: AuthContext = Depends(get_current_auth)):
        if auth.role not in roles and "admin" not in auth.role:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions",
            )
        return auth
    return checker


async def require_admin(auth: AuthContext = Depends(get_current_auth)) -> AuthContext:
    """Require admin role."""
    if auth.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required",
        )
    return auth


async def require_permission(permission: str):
    """Factory for permission-checking dependencies."""
    async def checker(auth: AuthContext = Depends(get_current_auth)):
        if permission not in auth.permissions and "admin" not in auth.permissions:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Permission '{permission}' required",
            )
        return auth
    return checker


async def get_optional_auth(
    request: Request,
    db: AsyncSession = Depends(get_db),
) -> Optional[AuthContext]:
    """
    Like get_current_auth but returns None instead of raising 401.
    Used for endpoints that work differently when authenticated (e.g., setup wizard).
    """
    try:
        return await get_current_auth(request, db)
    except HTTPException:
        return None


async def require_setup_mode(db: AsyncSession = Depends(get_db)) -> None:
    """Only allow access when no users exist (first-run setup)."""
    count = await get_user_count(db)
    if count > 0:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Setup already completed",
        )
