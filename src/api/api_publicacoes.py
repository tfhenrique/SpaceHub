
from flask import Blueprint, jsonify, request
from sqlalchemy import text

from . import engine


# Criar Blueprint das publicações
api_publicacoes = Blueprint(
    "api_publicacoes",
    __name__,
    url_prefix="/api/publicacoes"
)


# GET - Listar todas as publicações
@api_publicacoes.route("/", methods=["GET"])
def listar_publicacoes():

    try:
        with engine.connect() as conn:

            resultado = conn.execute(text("""
                SELECT
                    idPublicacao,
                    titulo,
                    conteudo,
                    data_publicacao,
                    membro_id
                FROM Publicacao
            """))

            publicacoes = []

            for linha in resultado:
                publicacoes.append({
                    "idPublicacao": linha.idPublicacao,
                    "titulo": linha.titulo,
                    "conteudo": linha.conteudo,
                    "data_publicacao": (
                        linha.data_publicacao.isoformat()
                        if linha.data_publicacao else None
                    ),
                    "membro_id": linha.membro_id
                })

            return jsonify(publicacoes), 200

    except Exception as erro:
        print("Erro ao listar publicações:", erro)
        return jsonify({"erro": "Erro ao consultar publicações"}), 500

@api_publicacoes.route("/", methods=["POST"])
def criar_publicacao():
    dados = request.get_json()

    if not dados:
        return jsonify({"erro": "Não foram enviados dados"}), 400

    titulo = dados.get("titulo")
    conteudo = dados.get("conteudo")
    membro_id = dados.get("membro_id")

    if not titulo or not conteudo or not membro_id:
        return jsonify({
            "erro": "Os campos titulo, conteudo e membro_id são obrigatórios"
        }), 400

    try:
        with engine.begin() as conn:
            resultado = conn.execute(
                text("""
                    INSERT INTO Publicacao (titulo, conteudo, membro_id)
                    OUTPUT INSERTED.idPublicacao
                    VALUES (:titulo, :conteudo, :membro_id)
                """),
                {
                    "titulo": titulo,
                    "conteudo": conteudo,
                    "membro_id": membro_id
                }
            )

            novo_id = resultado.scalar()

        return jsonify({
            "mensagem": "Publicação criada com sucesso",
            "idPublicacao": novo_id
        }), 201

    except Exception as erro:
        print("Erro ao criar publicação:", erro)
        return jsonify({"erro": "Não foi possível criar a publicação"}), 500


@api_publicacoes.route("/<int:id_publicacao>", methods=["GET"])
def obter_publicacao(id_publicacao):
    try:
        with engine.connect() as conn:
            resultado = conn.execute(
                text("""
                    SELECT
                        idPublicacao,
                        titulo,
                        conteudo,
                        data_publicacao,
                        membro_id
                    FROM Publicacao
                    WHERE idPublicacao = :id
                """),
                {"id": id_publicacao}
            )

            linha = resultado.fetchone()

            if linha is None:
                return jsonify({
                    "erro": "Publicação não encontrada"
                }), 404

            publicacao = {
                "idPublicacao": linha.idPublicacao,
                "titulo": linha.titulo,
                "conteudo": linha.conteudo,
                "data_publicacao": (
                    linha.data_publicacao.isoformat()
                    if linha.data_publicacao else None
                ),
                "membro_id": linha.membro_id
            }

            return jsonify(publicacao), 200

    except Exception as erro:
        print("Erro ao consultar publicação:", erro)
        return jsonify({
            "erro": "Erro ao consultar publicação"
        }), 500


@api_publicacoes.route("/<int:id_publicacao>", methods=["PUT"])
def atualizar_publicacao(id_publicacao):
    dados = request.get_json()

    if not dados:
        return jsonify({"erro": "Não foram enviados dados"}), 400

    titulo = dados.get("titulo")
    conteudo = dados.get("conteudo")

    if not titulo or not conteudo:
        return jsonify({
            "erro": "Os campos titulo e conteudo são obrigatórios"
        }), 400

    try:
        with engine.begin() as conn:
            resultado = conn.execute(
                text("""
                    UPDATE Publicacao
                    SET titulo = :titulo,
                        conteudo = :conteudo
                    WHERE idPublicacao = :id
                """),
                {
                    "titulo": titulo,
                    "conteudo": conteudo,
                    "id": id_publicacao
                }
            )

            if resultado.rowcount == 0:
                return jsonify({
                    "erro": "Publicação não encontrada"
                }), 404

        return jsonify({
            "mensagem": "Publicação atualizada com sucesso",
            "idPublicacao": id_publicacao
        }), 200

    except Exception as erro:
        print("Erro ao atualizar publicação:", erro)
        return jsonify({
            "erro": "Não foi possível atualizar a publicação"
        }), 500


@api_publicacoes.route("/<int:id_publicacao>", methods=["DELETE"])
def eliminar_publicacao(id_publicacao):
    try:
        with engine.begin() as conn:
            resultado = conn.execute(
                text("""
                    DELETE FROM Publicacao
                    WHERE idPublicacao = :id
                """),
                {"id": id_publicacao}
            )

            if resultado.rowcount == 0:
                return jsonify({
                    "erro": "Publicação não encontrada"
                }), 404

        return "", 204

    except Exception as erro:
        print("Erro ao eliminar publicação:", erro)
        return jsonify({
            "erro": "Não foi possível eliminar a publicação"
        }), 500
