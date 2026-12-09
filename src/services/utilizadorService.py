import bcrypt
from src.models.utilizador import Utilizador
from src.repositories.utilizadorRepository import UtilizadorRepository


class UtilizadorService:

    def __init__(self):
        self.repository = UtilizadorRepository()

    def registar_utilizador(self, login: str, senha: str) -> bool:
        # Verificar se já existe um utilizador com este login
        utilizador_existente = self.repository.buscar_por_login(login)
        if utilizador_existente:
            print("\n\033[93mAviso: Já existe um utilizador com este nome.\033[0m")
            return False

        # Gera o hash seguro com bcrypt (rounds=12) no service
        password_hash = bcrypt.hashpw(
            senha.encode("utf-8"), bcrypt.gensalt(rounds=12)
        ).decode("utf-8")

        # Cria o objeto Utilizador para enviar para o repository
        novo_utilizador = Utilizador(login=login, password_hash=password_hash)

        # Envia o objeto model para o repository inserir na base de dados
        return self.repository.inserir(novo_utilizador)

    def autenticar(self, login: str, senha: str) -> bool:
        # Vai buscar o objeto utilizador à base de dados
        utilizador = self.repository.buscar_por_login(login)

        if not utilizador or not utilizador.password_hash:
            return False

        senha_bytes = senha.encode("utf-8")
        hash_armazenado = utilizador.password_hash
        hash_bytes = (
            hash_armazenado.encode("utf-8")
            if isinstance(hash_armazenado, str)
            else hash_armazenado
        )

        # Verifica a password contra o hash bcrypt guardado
        return bcrypt.checkpw(senha_bytes, hash_bytes)

    def get_utilizador_id(self, login: str) -> int:
        # Vai buscar o utilizador à base de dados apenas com o login
        utilizador = self.repository.buscar_por_login(login)

        if not utilizador:
            return -1

        # Retorna o ID armazenado no objeto
        return utilizador.id

    def get_utilizador_info(self, id: int) -> Utilizador | None:
        # Retorna diretamente o objeto Utilizador encontrado pelo ID
        return self.repository.buscar_por_id(id)