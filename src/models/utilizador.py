from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

class Utilizador(UserMixin):
    def __init__(self, id=None, membro_id=None, login=None, password_hash=None, perfil='USER', ativo=True):
        self.id = id
        self.membro_id = membro_id
        self.login = login
        self.password_hash = password_hash
        self.perfil = perfil
        self._ativo = ativo

    @property
    def is_active(self):
        return bool(self._ativo)

    def set_password(self, password: str):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)