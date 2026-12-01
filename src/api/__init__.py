
from flask import Flask
from sqlalchemy import create_engine
from urllib.parse import quote_plus

from db.connection import DB_CONFIG


# Ligação SQLAlchemy ao SQL Server
connection_string = (
    "mssql+pyodbc:///?odbc_connect="
    + quote_plus(DB_CONFIG)
)

engine = create_engine(
    connection_string,
    pool_pre_ping=True
)


def criar_app():

    app = Flask(__name__)

    from .api_publicacoes import api_publicacoes

    app.register_blueprint(api_publicacoes)

    return app


if __name__ == "__main__":
    from sqlalchemy import text

    with engine.connect() as conn:
        resultado = conn.execute(text("SELECT 1"))
        print("Ligação SQLAlchemy:", resultado.scalar())