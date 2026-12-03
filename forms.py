from flask_wtf import FlaskForm
from wtforms import StringField, DateField, TimeField, SelectField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length


class ReservaForm(FlaskForm):
    membro_nome = StringField(
        "Membro",
        validators=[DataRequired(message="Indica o membro."), Length(max=100)],
    )
    tipo_recurso = SelectField(
        "Tipo de espaço",
        choices=[
            ("Posto", "Posto de trabalho"),
            ("Sala", "Sala de reuniões"),
        ],
        validators=[DataRequired()],
    )
    recurso_nome = StringField(
        "Posto ou Sala",
        validators=[DataRequired(message="Indica o posto ou a sala."), Length(max=50)],
    )
    data = DateField("Data", validators=[DataRequired(message="Seleciona a data.")])
    hora_inicio = TimeField("Hora de início", validators=[DataRequired(message="Indica a hora de início.")])
    hora_fim = TimeField("Hora de fim", validators=[DataRequired(message="Indica a hora de fim.")])
    notas = TextAreaField("Notas / Observações", validators=[Length(max=200)])
    submit = SubmitField("Guardar Reserva")