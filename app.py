from flask import Flask, render_template, redirect, url_for, flash
from forms import ReservaForm

app = Flask(__name__)
app.config["SECRET_KEY"] = "minha_chave_secreta_spacehub_2026"

RESERVAS_EXEMPLO = [
    {
        "titulo": "Posto #12 — Área Flex",
        "categoria": "Postos",
        "recurso_tipo": "Posto",
        "membro": "Tiago Francisco",
        "data": "2026-12-04",
        "horario": "09:00 - 13:00",
        "estado": "Confirmada",
        "custo": "0,00 €",
        "resumo": "Reserva de posto flexível para trabalho diário com acesso às zonas comuns do coworking.",
        "imagem": "https://images.unsplash.com/photo-1497366216548-37526070297c?w=400&auto=format&fit=crop",
    },
    {
        "titulo": "Sala Orion (6 lugares)",
        "categoria": "Salas",
        "recurso_tipo": "Sala",
        "membro": "Julia Queiroz",
        "data": "2026-12-04",
        "horario": "14:00 - 16:00",
        "estado": "Confirmada",
        "custo": "24,00 €",
        "resumo": "Reunião de equipa equipada com projetor e quadro branco para alinhamento do projeto.",
        "imagem": "https://images.unsplash.com/photo-1517502884422-41eaead166d4?w=400&auto=format&fit=crop",
    },
    {
        "titulo": "Posto #04 — Zona Dedicada",
        "categoria": "Postos",
        "recurso_tipo": "Posto",
        "membro": "Pedro De Sousa",
        "data": "2026-12-05",
        "horario": "10:00 - 18:00",
        "estado": "Pendente",
        "custo": "0,00 €",
        "resumo": "Ocupação de posto fixo durante o horário de funcionamento do espaço.",
        "imagem": "https://images.unsplash.com/photo-1527192491265-7e15c55b1ed2?w=400&auto=format&fit=crop",
    },
    {
        "titulo": "Sala Nebulosa (12 lugares)",
        "categoria": "Salas",
        "recurso_tipo": "Sala",
        "membro": "Inês Rodrigues",
        "data": "2026-12-06",
        "horario": "15:00 - 17:30",
        "estado": "Confirmada",
        "custo": "35,00 €",
        "resumo": "Sessão de apresentação e revisão de entregas com sistema de videoconferência.",
        "imagem": "https://images.unsplash.com/photo-1497215842964-222b430dc094?w=400&auto=format&fit=crop",
    },
]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/reservas")
def reservas_lista():
    return render_template("reservas/lista.html", reservas=RESERVAS_EXEMPLO)


@app.route("/reservas/nova", methods=["GET", "POST"])
def reservas_nova():
    form = ReservaForm()
    if form.validate_on_submit():
        flash("Reserva registada no SpaceHub com sucesso!", "success")
        return redirect(url_for("index"))
    return render_template("reservas/novo.html", form=form)


if __name__ == "__main__":
    app.run(debug=True)