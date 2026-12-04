from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from src.models.utilizador import Utilizador
import pyodbc
from db.connection import DB_CONFIG

app = Flask(__name__)
app.secret_key = 'spacehub_chave_secreta_sessao'

def get_connection():
    return pyodbc.connect(DB_CONFIG)

login_manager = LoginManager(app)
login_manager.login_view = 'auth_login'
login_manager.login_message = "Por favor inicie a sessão."


@login_manager.user_loader
def load_user(user_id):
    conn = get_connection() 
    cursor = conn.cursor()
    cursor.execute(
        "SELECT idUtilizador, membro_id, login_utiliador, password_hash, perfil, ativo "
        "FROM Utilizador WHERE idUtilizador = ?", (int(user_id),)
    )
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    if row:
        return Utilizador(id=row[0], membro_id=row[1], login=row[2], password_hash=row[3], perfil=row[4], ativo=row[5])
    return None

@app.route('/registo', methods=['GET', 'POST'])
def auth_registo():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT idUtilizador FROM Utilizador WHERE login_utiliador = ?", (email,))
        if cursor.fetchone():
            cursor.close()
            conn.close()
            flash('Este e-mail já está registado.', 'erro')
            return redirect(url_for('auth_registo'))

        novo_user = Utilizador(login=email)
        novo_user.set_password(password)

        cursor.execute(
            "INSERT INTO Utilizador (login_utiliador, password_hash, perfil, ativo)"
            "OUTPUT INSERTED.idUtilizador VALUES (?, ?, 'USER', 1)",
            (novo_user.login, novo_user.password_hash)
        )
        conn.commit()
        cursor.close()
        conn.close()

        login_user(novo_user)
        return redirect(url_for('index'))

    return render_template('auth/registo.html')

@app.route('/login', methods=['GET', 'POST'])
def auth_login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT idUtilizador, membro_id, login_utiliador, password_hash, perfil, ativo "
            "FROM Utilizador WHERE login_utiliador = ?", (email,)
        )
        row = cursor.fetchone()
        cursor.close()
        conn.close()

        if row:
            user = Utilizador(id=row[0], membro_id=row[1], login=row[2], password_hash=row[3], perfil=row[4], ativo=row[5])
            if user.check_password(password):
                login_user(user, remember="lembrar" in request.form)
                return redirect(url_for('index'))

        flash('E-mail ou palavra-passe incorretos.', 'erro')

    return render_template('auth/login.html')

@app.route('/logout')
@login_required
def auth_logout():
    logout_user()
    return redirect(url_for('auth_login'))

@app.route('/')
@login_required
def index():
    return render_template("index.html")

@app.route('/reservas')
@login_required
def reservas():
    return render_template("reservas.html")

if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)