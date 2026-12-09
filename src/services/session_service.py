import os
from datetime import datetime, timedelta, timezone
import jwt

SECRET_KEY = os.environ.get("SPACEHUB_SECRET", "dev-secret")
ALGORITHM = "HS256"


def _ler_campo(utilizador, campo: str):
    if isinstance(utilizador, dict):
        return utilizador.get(campo)
    return getattr(utilizador, campo, None)


def criar_token(utilizador, horas_validade: int = 8) -> str:
    login = _ler_campo(utilizador, "login")
    perfil = _ler_campo(utilizador, "perfil")

    expiracao = datetime.now(timezone.utc) + timedelta(hours=horas_validade)
    payload = {
        "login": login,
        "perfil": perfil,
        "exp": expiracao,
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def validar_token(token: str) -> dict | None:
    if not token:
        return None
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])    
    except jwt.PyJWTError:
        return None