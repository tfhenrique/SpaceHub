from functools import wraps
from flask import request, jsonify
from src.services.session_service import validar_token

PERFIS_VALIDOS = ("Membro", "Secretaria", "Administrador")

PERMISSOES_RECURSO = {
    "reservar_espacos": {"Membro", "Secretaria", "Administrador"},
    "gerir_membros_planos": {"Secretaria", "Administrador"},
    "relatorios_configuracoes": {"Administrador"},
}


def obter_payload_da_requisicao() -> dict | None:
    auth_header = request.headers.get("Authorization", "")
    token = None

    if auth_header.startswith("Bearer "):
        token = auth_header.removeprefix("Bearer ").strip()
    elif request.cookies.get("spacehub_token"):
        token = request.cookies.get("spacehub_token")
    elif request.is_json and request.get_json(silent=True):
        token = request.get_json(silent=True).get("token")

    if not token:
        return None

    return validar_token(token)


def verificar_permissao(perfil: str | None, *perfis_permitidos: str) -> bool:
    if not perfil or perfil not in PERFIS_VALIDOS:
        return False
    return perfil in perfis_permitidos


def exigir_perfis(*perfis_permitidos: str):
    def decorador(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            payload = obter_payload_da_requisicao()
            if not payload:
                return jsonify({"erro": "Token inválido ou expirado"}), 401

            perfil = payload.get("perfil")
            if not verificar_permissao(perfil, *perfis_permitidos):
                return jsonify({"erro": "Acesso negado para o perfil atual"}), 403

            request.utilizador_atual = payload
            return func(*args, **kwargs)

        return wrapper

    return decorador