from __future__ import annotations

import os
from datetime import datetime, timedelta, timezone

import jwt

from app.domain.models import Perfil, TokenClaims, Usuario


class JwtTokenService:
    def __init__(self, secret_key: str | None = None, expires_in: int = 3600) -> None:
        self._secret_key = secret_key or os.getenv(
            "APP_JWT_SECRET",
            "dev-secret-teste-banco-c4-para-mvp-com-32-bytes",
        )
        self._expires_in = expires_in

    def issue(self, usuario: Usuario) -> tuple[str, int]:
        now = datetime.now(timezone.utc)
        payload = {
            "sub": usuario.id,
            "email": usuario.email,
            "perfil": usuario.perfil.value,
            "filial_id": usuario.filial_id,
            "iat": int(now.timestamp()),
            "exp": int((now + timedelta(seconds=self._expires_in)).timestamp()),
        }
        token = jwt.encode(payload, self._secret_key, algorithm="HS256")
        return token, self._expires_in

    def verify(self, token: str) -> TokenClaims:
        payload = jwt.decode(token, self._secret_key, algorithms=["HS256"])
        return TokenClaims(
            user_id=payload["sub"],
            email=payload["email"],
            perfil=Perfil(payload["perfil"]),
            filial_id=payload["filial_id"],
        )
