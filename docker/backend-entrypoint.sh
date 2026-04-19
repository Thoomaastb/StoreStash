#!/bin/sh
set -e

# Auto-generate SECRET_KEY if not set
if [ -z "$SECRET_KEY" ]; then
  export SECRET_KEY=$(python -c "import secrets; print(secrets.token_urlsafe(32))")
  echo "⚠️  SECRET_KEY was not set — auto-generated a random key." >&2
  echo "⚠️  Sessions will NOT survive container restarts!" >&2
  echo "⚠️  Set SECRET_KEY in your .env file for production use." >&2
fi

exec uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 2
