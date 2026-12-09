import time
import unittest
from unittest.mock import MagicMock
import bcrypt

from src.services.session_service import criar_token, validar_token
from src.services.utilizadorService import UtilizadorService


class FakeUtilizador:
    def __init__(self, user_id: int, login: str, password_hash: str, perfil: str):
        self.id = user_id
        self.login = login
        self.password_hash = password_hash
        self.perfil = perfil


class TestAutenticacao(unittest.TestCase):
    def setUp(self):
        self.senha_correta = "Segredo123!"
        hash_bcrypt = bcrypt.hashpw(
            self.senha_correta.encode("utf-8"), bcrypt.gensalt(rounds=12)
        ).decode("utf-8")

        self.utilizador_fake = FakeUtilizador(
            user_id=1,
            login="tiago",
            password_hash=hash_bcrypt,
            perfil="Membro",
        )

        self.service = UtilizadorService()
        self.service.repository = MagicMock()
        self.service.repository.buscar_por_login.side_effect = (
            lambda login: self.utilizador_fake if login == "tiago" else None
        )

    # 4 casos: (a) login correto, (b) login incorreto, (c) token válido e (d) token expirado
    def test_a_login_correto(self):
        resultado = self.service.autenticar("tiago", self.senha_correta)
        self.assertTrue(resultado)

    def test_b_login_incorreto(self):
        resultado_senha_errada = self.service.autenticar("tiago", "SenhaErrada")
        resultado_user_inexistente = self.service.autenticar("desconhecido", self.senha_correta)
        self.assertFalse(resultado_senha_errada)
        self.assertFalse(resultado_user_inexistente)

    def test_c_token_valido(self):
        token = criar_token(self.utilizador_fake, horas_validade=8)
        payload = validar_token(token)
        self.assertIsNotNone(payload)
        self.assertEqual(payload.get("login"), "tiago")
        self.assertEqual(payload.get("perfil"), "Membro")

    def test_d_token_expirado(self):
        # Define validade curta (~1 segundo) para testar expiração do JWT
        token = criar_token(self.utilizador_fake, horas_validade=1 / 3600)
        time.sleep(2)
        payload = validar_token(token)
        self.assertIsNone(payload)


if __name__ == "__main__":
    unittest.main()