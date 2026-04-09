from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field

from app.api.dependencies import ServiceContainer, get_container
from app.application.use_cases import AutenticacaoInvalidaError
from app.domain.ports import AutenticarUsuarioCommand

router = APIRouter(prefix="/auth", tags=["auth"])


class LoginRequest(BaseModel):
    email: str = Field(min_length=3)
    senha: str = Field(min_length=3)


class LoginUserResponse(BaseModel):
    id: str
    nome: str
    email: str
    perfil: str
    filial_id: str


class LoginResponse(BaseModel):
    access_token: str
    token_type: str
    expires_in: int
    user: LoginUserResponse


@router.post("/login", response_model=LoginResponse)
def login(
    payload: LoginRequest,
    container: ServiceContainer = Depends(get_container),
) -> LoginResponse:
    try:
        session = container.autenticar_usuario.execute(
            AutenticarUsuarioCommand(email=payload.email, senha=payload.senha)
        )
    except AutenticacaoInvalidaError as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(exc)) from exc

    return LoginResponse(
        access_token=session.access_token,
        token_type="bearer",
        expires_in=session.expires_in,
        user=LoginUserResponse(
            id=session.usuario.id,
            nome=session.usuario.nome,
            email=session.usuario.email,
            perfil=session.usuario.perfil.value,
            filial_id=session.usuario.filial_id,
        ),
    )
