class Publicacao:

    def __init__(
        self,
        idPublicacao=None,
        titulo="",
        conteudo="",
        data_publicacao=None,
        membro_id=None
    ):
        self.idPublicacao = idPublicacao
        self.titulo = titulo
        self.conteudo = conteudo
        self.data_publicacao = data_publicacao
        self.membro_id = membro_id

    def to_dict(self):
        return {
            "idPublicacao": self.idPublicacao,
            "titulo": self.titulo,
            "conteudo": self.conteudo,
            "data_publicacao": str(self.data_publicacao)
                if self.data_publicacao else None,
            "membro_id": self.membro_id
        }