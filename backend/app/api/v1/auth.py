"""
StoreStash — Auth API
Login, logout, setup wizard, user management, API keys, kiosk devices.
"""

import time
import uuid
from collections import defaultdict
from typing import Optional
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, Request, Response, status
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.auth import (
    get_current_auth,
    require_admin,
    require_setup_mode,
    COOKIE_NAME,
)
from app.services.auth_service import (
    AuthContext,
    create_user,
    get_user_by_username,
    list_users,
    create_session,
    delete_session,
    create_api_key,
    create_kiosk_device,
    verify_password,
    log_auth_event,
    get_user_count,
    update_user_password,
    DUMMY_HASH,
)

router = APIRouter(prefix="/auth", tags=["Auth"])

# ─── Rate Limiter ─────────────────────────────────────────

RATE_WINDOW = 900  # 15 minutes
MAX_PER_USERNAME = 5
MAX_PER_IP = 20

_fail_by_username: dict[str, list[float]] = defaultdict(list)
_fail_by_ip: dict[str, list[float]] = defaultdict(list)


def _check_rate_limit(username: str, ip: str) -> None:
    """Raise 429 if login rate limit exceeded."""
    now = time.time()
    cutoff = now - RATE_WINDOW

    # Clean old entries
    _fail_by_username[username] = [t for t in _fail_by_username[username] if t > cutoff]
    _fail_by_ip[ip] = [t for t in _fail_by_ip[ip] if t > cutoff]

    if len(_fail_by_username[username]) >= MAX_PER_USERNAME:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Too many login attempts. Try again later.",
        )
    if len(_fail_by_ip[ip]) >= MAX_PER_IP:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Too many login attempts. Try again later.",
        )


def _record_failure(username: str, ip: str) -> None:
    """Record a failed login attempt."""
    now = time.time()
    _fail_by_username[username].append(now)
    _fail_by_ip[ip].append(now)


# ─── Allowed values ───────────────────────────────────────

VALID_SCOPES = {"read", "write", "consume", "admin"}
VALID_KIOSK_PERMISSIONS = {"read", "consume", "add_stock", "create_product", "edit", "scan"}


# ─── Schemas ──────────────────────────────────────────────

class LoginRequest(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=1)


class SetupRequest(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=12, max_length=200)
    display_name: Optional[str] = Field(None, max_length=200)
    language: str = Field("de", max_length=10)


class CreateUserRequest(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=12, max_length=200)
    role: str = Field("user", pattern=r"^(viewer|user|admin)$")
    display_name: Optional[str] = Field(None, max_length=200)


class ChangePasswordRequest(BaseModel):
    new_password: str = Field(..., min_length=12, max_length=200)


class CreateApiKeyRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    scopes: list[str] = Field(default=["read"])


class CreateKioskRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    permissions: list[str] = Field(default=["read", "consume"])


class UserResponse(BaseModel):
    id: uuid.UUID
    username: str
    display_name: Optional[str]
    role: str
    is_active: bool
    last_login_at: Optional[datetime]
    created_at: datetime


class AuthStatusResponse(BaseModel):
    authenticated: bool
    auth_enabled: bool
    setup_required: bool
    user: Optional[dict] = None


# ─── Setup Wizard ─────────────────────────────────────────

@router.get("/status")
async def auth_status(
    request: Request,
    db: AsyncSession = Depends(get_db),
):
    """Check auth status — used by frontend to decide what to show."""
    from app.core.config import get_settings
    settings = get_settings()

    user_count = await get_user_count(db)
    setup_required = user_count == 0 and settings.auth_enabled

    # Try to get current auth
    auth: Optional[AuthContext] = None
    session_token = request.cookies.get(COOKIE_NAME)
    if session_token:
        from app.services.auth_service import validate_session
        auth = await validate_session(db, session_token)

    return AuthStatusResponse(
        authenticated=auth is not None,
        auth_enabled=settings.auth_enabled,
        setup_required=setup_required,
        user={
            "username": auth.username,
            "role": auth.role,
        } if auth else None,
    )


@router.post("/setup", status_code=status.HTTP_201_CREATED)
async def setup_wizard(
    data: SetupRequest,
    request: Request,
    response: Response,
    db: AsyncSession = Depends(get_db),
    _: None = Depends(require_setup_mode),
):
    """First-run setup — create admin account. Only works when no users exist."""
    user = await create_user(
        db,
        username=data.username,
        password=data.password,
        role="admin",
        display_name=data.display_name,
    )

    # Auto-login
    raw_token, session = await create_session(
        db, user,
        ip_address=request.client.host if request.client else None,
        user_agent=request.headers.get("user-agent"),
    )

    await log_auth_event(
        db, "setup_complete",
        user_id=user.id, username=user.username,
        ip_address=request.client.host if request.client else None,
    )

    await db.commit()

    response.set_cookie(
        key=COOKIE_NAME,
        value=raw_token,
        httponly=True,
        samesite="strict",
        secure=request.url.scheme == "https",
        max_age=60 * 60 * 24 * 7,  # 7 days
        path="/",
    )

    return {"message": "Setup complete", "username": user.username, "role": user.role}


# ─── Login / Logout ──────────────────────────────────────

@router.post("/login")
async def login(
    data: LoginRequest,
    request: Request,
    response: Response,
    db: AsyncSession = Depends(get_db),
):
    """Authenticate with username and password."""
    client_ip = request.client.host if request.client else "unknown"

    # Rate limiting
    _check_rate_limit(data.username, client_ip)

    user = await get_user_by_username(db, data.username)

    # Always run password check to prevent timing side-channel
    if not user:
        verify_password("dummy", DUMMY_HASH)
        _record_failure(data.username, client_ip)
        await log_auth_event(
            db, "login_failed", username=data.username,
            ip_address=client_ip,
            detail="Invalid credentials",
        )
        await db.commit()
        raise HTTPException(status_code=401, detail="Invalid credentials")

    if not verify_password(data.password, user.password_hash):
        _record_failure(data.username, client_ip)
        await log_auth_event(
            db, "login_failed", user_id=user.id, username=user.username,
            ip_address=client_ip,
            detail="Invalid credentials",
        )
        await db.commit()
        raise HTTPException(status_code=401, detail="Invalid credentials")

    raw_token, session = await create_session(
        db, user,
        ip_address=client_ip,
        user_agent=request.headers.get("user-agent"),
    )

    await log_auth_event(
        db, "login_success", user_id=user.id, username=user.username,
        ip_address=client_ip,
    )

    await db.commit()

    response.set_cookie(
        key=COOKIE_NAME,
        value=raw_token,
        httponly=True,
        samesite="strict",
        secure=request.url.scheme == "https",
        max_age=60 * 60 * 24 * 7,
        path="/",
    )

    return {"message": "Login successful", "username": user.username, "role": user.role}


@router.post("/logout")
async def logout(
    request: Request,
    response: Response,
    db: AsyncSession = Depends(get_db),
):
    """Logout — delete session server-side and clear cookie."""
    session_token = request.cookies.get(COOKIE_NAME)
    if session_token:
        await delete_session(db, session_token)
        await db.commit()

    response.delete_cookie(key=COOKIE_NAME, path="/")
    return {"message": "Logged out"}


# ─── User Management (Admin only) ────────────────────────

@router.get("/users", response_model=list[UserResponse])
async def get_users(
    db: AsyncSession = Depends(get_db),
    auth: AuthContext = Depends(require_admin),
):
    """List all users (admin only)."""
    users = await list_users(db)
    return [
        UserResponse(
            id=u.id, username=u.username, display_name=u.display_name,
            role=u.role, is_active=u.is_active,
            last_login_at=u.last_login_at, created_at=u.created_at,
        ) for u in users
    ]


@router.post("/users", status_code=status.HTTP_201_CREATED)
async def create_new_user(
    data: CreateUserRequest,
    db: AsyncSession = Depends(get_db),
    auth: AuthContext = Depends(require_admin),
):
    """Create a new user (admin only)."""
    existing = await get_user_by_username(db, data.username)
    if existing:
        raise HTTPException(status_code=409, detail="Username already exists")

    user = await create_user(
        db, username=data.username, password=data.password,
        role=data.role, display_name=data.display_name,
    )
    await db.commit()

    return {"message": "User created", "id": str(user.id), "username": user.username}


@router.post("/users/{user_id}/password")
async def reset_user_password(
    user_id: uuid.UUID,
    data: ChangePasswordRequest,
    db: AsyncSession = Depends(get_db),
    auth: AuthContext = Depends(require_admin),
):
    """Reset a user's password (admin only). Invalidates all sessions."""
    success = await update_user_password(db, user_id, data.new_password)
    if not success:
        raise HTTPException(status_code=404, detail="User not found")
    await db.commit()
    return {"message": "Password updated, all sessions invalidated"}


# ─── API Keys (Admin only) ───────────────────────────────

@router.post("/api-keys", status_code=status.HTTP_201_CREATED)
async def create_new_api_key(
    data: CreateApiKeyRequest,
    db: AsyncSession = Depends(get_db),
    auth: AuthContext = Depends(require_admin),
):
    """Create an API key. The key is shown ONCE in the response."""
    # Validate scopes
    invalid = set(data.scopes) - VALID_SCOPES
    if invalid:
        raise HTTPException(400, f"Invalid scopes: {invalid}. Allowed: {VALID_SCOPES}")

    full_key, api_key = await create_api_key(
        db, name=data.name, created_by_id=auth.user_id, scopes=data.scopes,
    )
    await log_auth_event(
        db, "key_created", user_id=auth.user_id, username=auth.username,
        detail=f"API key '{data.name}' created",
    )
    await db.commit()

    return {
        "message": "API key created — save this key, it won't be shown again!",
        "key": full_key,
        "prefix": api_key.key_prefix,
        "name": api_key.name,
        "scopes": api_key.scopes,
    }


# ─── Kiosk Devices (Admin only) ──────────────────────────

@router.post("/kiosk", status_code=status.HTTP_201_CREATED)
async def create_kiosk(
    data: CreateKioskRequest,
    db: AsyncSession = Depends(get_db),
    auth: AuthContext = Depends(require_admin),
):
    """Create a kiosk device token. Token shown ONCE."""
    # Validate permissions
    invalid = set(data.permissions) - VALID_KIOSK_PERMISSIONS
    if invalid:
        raise HTTPException(400, f"Invalid permissions: {invalid}. Allowed: {VALID_KIOSK_PERMISSIONS}")

    raw_token, device = await create_kiosk_device(
        db, name=data.name, created_by=auth.user_id, permissions=data.permissions,
    )
    await log_auth_event(
        db, "kiosk_created", user_id=auth.user_id, username=auth.username,
        detail=f"Kiosk device '{data.name}' created",
    )
    await db.commit()

    return {
        "message": "Kiosk device created — save this token, it won't be shown again!",
        "token": raw_token,
        "name": device.name,
        "permissions": device.permissions,
    }
