import os
from datetime import timedelta

from dotenv import load_dotenv

load_dotenv()  # baca file .env (hanya untuk lokal; di Vercel pakai Environment Variables)

# Vercel otomatis mengisi variabel VERCEL=1
ON_VERCEL = bool(os.environ.get("VERCEL"))


def _require(name):
    value = os.environ.get(name)
    if value:
        return value
    if ON_VERCEL:
        raise RuntimeError(
            f"Environment variable {name} belum diisi. "
            "Isi di Vercel: Project > Settings > Environment Variables, lalu redeploy."
        )
    # Hanya untuk pengembangan lokal. Jangan dipakai di production.
    return f"dev-only-{name.lower()}-ganti-lewat-env"


class Config:
    SECRET_KEY = _require("SECRET_KEY")
    JWT_SECRET_KEY = _require("JWT_SECRET_KEY")
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)

    # Cookie session yang aman
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = ON_VERCEL  # HTTPS otomatis di Vercel
    PERMANENT_SESSION_LIFETIME = timedelta(hours=8)
