# forms.py
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length

class PublicacaoForm(FlaskForm):
    titulo = StringField("Título", validators=[DataRequired(message="O título é obrigatório."), Length(min=5, message="O título deve ter pelo menos 5 caracteres.")])
    categoria = StringField("Categoria", validators=[DataRequired(message="A categoria é obrigatória.")])
    conteudo = TextAreaField("Conteúdo", validators=[DataRequired(message="O conteúdo é obrigatório."), Length(min=10, message="O conteúdo deve ter pelo menos 10 caracteres.")])
    submit = SubmitField("Guardar")