from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import timedelta

from app.core.database import get_db
from app.core.security import verify_password, create_access_token
from app.core.config import settings
from app.schemas.auth import LoginRequest, Token
from app.schemas.user import User as UserSchema
from app.crud.user import get_user_by_email, get_user_by_email_or_name
from app.core.dependencies import get_current_user

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=Token)
def login(credentials: LoginRequest, db: Session = Depends(get_db)):
    """
    Endpoint de login que retorna token JWT.
    Valida email ou nome de usuário e senha, retorna token com expiração de 24h.
    """
    # Buscar usuário por email ou nome
    user = get_user_by_email_or_name(db, identifier=credentials.email)

    # Validar existência e senha
    if not user or not verify_password(credentials.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou senha incorretos",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Criar token JWT
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email, "user_id": user.id, "role": user.role},
        expires_delta=access_token_expires
    )

    return Token(access_token=access_token)


@router.get("/me", response_model=UserSchema)
def get_me(current_user = Depends(get_current_user)):
    """
    Retorna dados do usuário autenticado.
    Requer token JWT válido no header Authorization: Bearer <token>
    """
    return current_user


@router.post("/logout")
def logout():
    """
    Endpoint de logout (stateless - apenas informativo).
    Frontend deve remover token do localStorage.
    """
    return {"message": "Logout realizado com sucesso"}
