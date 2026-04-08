"""
StoreStash — Auth Service
Password hashing (Argon2id), session management, and token validation.
"""

import hashlib
import secrets
import uuid
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Optional

from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from sqlalchemy import select, func, delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.config import get_settings
from app.models.auth import User, Session, KioskDevice, ApiKey, AuthLog

settings = get_settings()

# Argon2id — OWASP recommended parameters
ph = PasswordHasher(
    memory_cost=65536,  # 64 MB
    time_cost=3,
    parallelism=4,
)

# Pre-compute a dummy hash for timing-safe login checks (H3 fix)
DUMMY_HASH = ph.hash("storestash-dummy-password-for-timing-protection")


# ─── Data Structures ───────────────────────────────────────

@dataclass
class AuthContext:
    """Result of authentication — attached to every request."""
    user_id: Optional[uuid.UUID]
    username: Optional[str]
    role: str  # 'viewer', 'user', 'admin'
    permissions: list[str]
    auth_type: str  # 'session', 'api_key', 'kiosk'
    device_name: Optional[str] = None


# ─── Password Hashing ──────────────────────────────────────

def hash_password(password: str) -> str:
    """Hash password with Argon2id."""
    pepper = settings.auth_pepper if hasattr(settings, 'auth_pepper') and settings.auth_pepper else ""
    return ph.hash(password + pepper)


def verify_password(password: str, password_hash: str) -> bool:
    """Verify password against Argon2id hash. Constant-time."""
    pepper = settings.auth_pepper if hasattr(settings, 'auth_pepper') and settings.auth_pepper else ""
    try:
        return ph.verify(password_hash, password + pepper)
    except VerifyMismatchError:
        return False


# ─── Token Utilities ───────────────────────────────────────

def generate_token() -> str:
    """Generate a 256-bit random token."""
    return secrets.token_urlsafe(32)


def hash_token(token: str) -> str:
    """SHA-256 hash of a token for storage."""
    return hashlib.sha256(token.encode()).hexdigest()


def generate_api_key() -> tuple[str, str]:
    """Generate API key. Returns (full_key, prefix)."""
    random_part = secrets.token_urlsafe(30)
    full_key = f"ss_live_{random_part}"
    prefix = full_key[:12]
    return full_key, prefix


# ─── User Management ──────────────────────────────────────

async def get_user_count(db: AsyncSession) -> int:
    """Count total users — used to detect first-run."""
    result = await db.execute(select(func.count()).select_from(User))
    return result.scalar() or 0


async def create_user(
    db: AsyncSession,
    username: str,
    password: str,
    role: str = "user",
    display_name: Optional[str] = None,
    email: Optional[str] = None,
) -> User:
    """Create a new user with Argon2id hashed password."""
    user = User(
        username=username,
        password_hash=hash_password(password),
        role=role,
        display_name=display_name,
        email=email,
    )
    db.add(user)
    await db.flush()
    await db.refresh(user)
    return user


async def get_user_by_username(db: AsyncSession, username: str) -> Optional[User]:
    result = await db.execute(
        select(User).where(User.username == username, User.is_active == True)
    )
    return result.scalar_one_or_none()


async def get_user_by_id(db: AsyncSession, user_id: uuid.UUID) -> Optional[User]:
    result = await db.execute(
        select(User).where(User.id == user_id, User.is_active == True)
    )
    return result.scalar_one_or_none()


async def list_users(db: AsyncSession) -> list[User]:
    result = await db.execute(select(User).order_by(User.created_at))
    return list(result.scalars().all())


async def update_user_password(db: AsyncSession, user_id: uuid.UUID, new_password: str) -> bool:
    """Change password and invalidate all sessions except current."""
    user = await get_user_by_id(db, user_id)
    if not user:
        return False
    user.password_hash = hash_password(new_password)
    # Invalidate all sessions
    await db.execute(delete(Session).where(Session.user_id == user_id))
    await db.flush()
    return True


# ─── Session Management ───────────────────────────────────

async def create_session(
    db: AsyncSession,
    user: User,
    ip_address: Optional[str] = None,
    user_agent: Optional[str] = None,
    device_name: Optional[str] = None,
) -> tuple[str, Session]:
    """Create a new session. Returns (raw_token, session)."""
    # Enforce max sessions per user (10)
    existing = await db.execute(
        select(func.count()).select_from(Session).where(Session.user_id == user.id)
    )
    count = existing.scalar() or 0
    if count >= 10:
        # Delete oldest session
        oldest = await db.execute(
            select(Session)
            .where(Session.user_id == user.id)
            .order_by(Session.last_active_at.asc())
            .limit(1)
        )
        old_session = oldest.scalar_one_or_none()
        if old_session:
            await db.delete(old_session)

    raw_token = generate_token()
    session = Session(
        user_id=user.id,
        token_hash=hash_token(raw_token),
        ip_address=ip_address,
        user_agent=user_agent[:500] if user_agent else None,
        device_name=device_name,
        expires_at=datetime.now(timezone.utc) + timedelta(days=7),
    )
    db.add(session)

    # Update last login
    user.last_login_at = datetime.now(timezone.utc)
    await db.flush()

    return raw_token, session


async def validate_session(db: AsyncSession, raw_token: str) -> Optional[AuthContext]:
    """Validate a session token from cookie. Returns AuthContext or None."""
    token_h = hash_token(raw_token)
    now = datetime.now(timezone.utc)
    result = await db.execute(
        select(Session)
        .options(selectinload(Session.user))
        .where(
            Session.token_hash == token_h,
            Session.expires_at > now,
        )
    )
    session = result.scalar_one_or_none()
    if not session or not session.user or not session.user.is_active:
        return None

    # Idle timeout: reject if last activity > 24 hours ago (M2 fix)
    idle_limit = now - timedelta(hours=24)
    if session.last_active_at and session.last_active_at < idle_limit:
        await db.delete(session)
        await db.flush()
        return None

    # Update last active
    session.last_active_at = now
    await db.flush()

    return AuthContext(
        user_id=session.user.id,
        username=session.user.username,
        role=session.user.role,
        permissions=_role_permissions(session.user.role),
        auth_type="session",
        device_name=session.device_name,
    )


async def delete_session(db: AsyncSession, raw_token: str) -> bool:
    """Delete a session (logout)."""
    token_h = hash_token(raw_token)
    result = await db.execute(
        select(Session).where(Session.token_hash == token_h)
    )
    session = result.scalar_one_or_none()
    if session:
        await db.delete(session)
        await db.flush()
        return True
    return False


async def cleanup_expired_sessions(db: AsyncSession) -> int:
    """Delete expired sessions. Run on startup or via cron."""
    result = await db.execute(
        delete(Session).where(Session.expires_at <= datetime.now(timezone.utc))
    )
    await db.flush()
    return result.rowcount


# ─── API Key Management ───────────────────────────────────

async def create_api_key(
    db: AsyncSession,
    name: str,
    created_by_id: uuid.UUID,
    scopes: list[str],
) -> tuple[str, ApiKey]:
    """Create an API key. Returns (full_key_shown_once, api_key_record)."""
    full_key, prefix = generate_api_key()
    api_key = ApiKey(
        name=name,
        key_hash=hash_token(full_key),
        key_prefix=prefix,
        scopes=scopes,
        created_by_id=created_by_id,
    )
    db.add(api_key)
    await db.flush()
    await db.refresh(api_key)
    return full_key, api_key


async def validate_api_key(db: AsyncSession, raw_key: str) -> Optional[AuthContext]:
    """Validate an API key from Authorization header."""
    key_h = hash_token(raw_key)
    result = await db.execute(
        select(ApiKey).where(
            ApiKey.key_hash == key_h,
            ApiKey.is_active == True,
        )
    )
    api_key = result.scalar_one_or_none()
    if not api_key:
        return None

    # Check expiry
    if api_key.expires_at and api_key.expires_at < datetime.now(timezone.utc):
        return None

    # Update last used
    api_key.last_used_at = datetime.now(timezone.utc)
    await db.flush()

    return AuthContext(
        user_id=api_key.created_by_id,
        username=None,
        role="api",
        permissions=api_key.scopes if isinstance(api_key.scopes, list) else list(api_key.scopes),
        auth_type="api_key",
        device_name=api_key.name,
    )


# ─── Kiosk Token Management ──────────────────────────────

async def create_kiosk_device(
    db: AsyncSession,
    name: str,
    created_by: uuid.UUID,
    permissions: list[str],
) -> tuple[str, KioskDevice]:
    """Create a kiosk device. Returns (raw_token, kiosk_device)."""
    raw_token = generate_token()
    device = KioskDevice(
        name=name,
        token_hash=hash_token(raw_token),
        permissions=permissions,
        created_by=created_by,
    )
    db.add(device)
    await db.flush()
    await db.refresh(device)
    return raw_token, device


async def validate_kiosk_token(db: AsyncSession, raw_token: str) -> Optional[AuthContext]:
    """Validate a kiosk device token."""
    token_h = hash_token(raw_token)
    result = await db.execute(
        select(KioskDevice).where(
            KioskDevice.token_hash == token_h,
            KioskDevice.is_active == True,
        )
    )
    device = result.scalar_one_or_none()
    if not device:
        return None

    device.last_seen_at = datetime.now(timezone.utc)
    await db.flush()

    perms = device.permissions if isinstance(device.permissions, list) else list(device.permissions)
    return AuthContext(
        user_id=None,
        username=None,
        role="kiosk",
        permissions=perms,
        auth_type="kiosk",
        device_name=device.name,
    )


# ─── Auth Log ─────────────────────────────────────────────

async def log_auth_event(
    db: AsyncSession,
    event: str,
    user_id: Optional[uuid.UUID] = None,
    username: Optional[str] = None,
    ip_address: Optional[str] = None,
    user_agent: Optional[str] = None,
    detail: Optional[str] = None,
) -> None:
    log = AuthLog(
        event=event,
        user_id=user_id,
        username=username,
        ip_address=ip_address,
        user_agent=user_agent[:500] if user_agent else None,
        detail=detail,
    )
    db.add(log)
    await db.flush()


# ─── Helpers ──────────────────────────────────────────────

def _role_permissions(role: str) -> list[str]:
    """Map role to permissions list."""
    perms = {
        "viewer": ["read"],
        "user": ["read", "consume", "add_stock", "create_product", "edit", "scan"],
        "admin": ["read", "consume", "add_stock", "create_product", "edit", "scan",
                   "manage_users", "manage_keys", "manage_kiosk", "admin"],
    }
    return perms.get(role, ["read"])
