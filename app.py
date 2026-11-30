# app.py
from flask import Flask, render_template, request, redirect, url_for, flash
from forms import PublicacaoForm
from db.connection import DB_CONFIG
import pyodbc

app = Flask(__name__)
# Necessário para proteção CSRF e mensagens flash
app.config["SECRET_KEY"] = "minha_chave_secreta_spacehub_2026"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/publicacoes/novo", methods=["GET", "POST"])
def publicacoes_novo():
    form = PublicacaoForm()
    if form.validate_on_submit():
        titulo = form.titulo.data
        categoria = form.categoria.data
        conteudo = form.conteudo.data
        
        # Exemplo de inserção via pyodbc (caso venham a ter a tabela Publicacao)
        """
        try:
            conn = pyodbc.connect(DB_CONFIG)
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO Publicacao (titulo, categoria, conteudo) VALUES (?, ?, ?)",
                (titulo, categoria, conteudo)
            )
            conn.commit()
            conn.close()
        except Exception as e:
            print(f"Erro na BD: {e}")
        """
        
        # Mensagem flash de sucesso exigida pelo enunciado
        flash("Publicação no hub espacial adicionada com sucesso!", "success")
        return redirect(url_for("index"))
        
    return render_template("publicacoes/novo.html", form=form)

if __name__ == "__main__":
    app.run(debug=True)