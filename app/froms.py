"""Validação de entrada. Dados são validados antes de processados."""

from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SubmitField, BooleanField
from wtforms.validators import DataRequired, InputRequired, NumberRange

from .models import Produto


    
class VagaoForm(FlaskForm):
    modelo = StringField("Modelo", validators=[DataRequired()])
    numero = IntegerField("Número", validators=[InputRequired(), NumberRange(min=0)])
    tara = IntegerField("Tara", validators=[InputRequired(), NumberRange(min=0)])
    submit = SubmitField("Salvar")

    def validate_numero(self, field):
        """Valida se o número do vagão é único no banco de dados."""
        if Produto.query.filter_by(numero=field.data).first():
            raise ValueError("Número já cadastrado. Por favor, escolha outro número.")

    def validate_tara(self, field):
        """Valida se o campo 'tara' é um número não negativo."""
        if field.data < 0:
            raise ValueError("O campo 'tara' deve ser um valor não negativo.") 


class LocomotivaForm(FlaskForm):
    modelo = StringField("Modelo", validators=[DataRequired()])
    interna_externa = StringField("Interna/Externa", validators=[DataRequired()])
    numero = IntegerField("Número", validators=[InputRequired(), NumberRange(min=0)])
    potencia = IntegerField("Potência", validators=[InputRequired(), NumberRange(min=0)])
    submit = SubmitField("Salvar")

    def validate_numero(self, field):
        """Valida se o número da locomotiva é único no banco de dados."""
        if Produto.query.filter_by(numero=field.data).first():
            raise ValueError("Número já cadastrado. Por favor, escolha outro número.")

    def validate_potencia(self, field):
        """Valida se o campo 'potência' é um número não negativo."""
        if field.data < 0:
            raise ValueError("O campo 'potência' deve ser um valor não negativo.")

class ManutencaoVagaoForm(FlaskForm):
    descricao = StringField("Descrição", validators=[DataRequired()])
    data = StringField("Data", validators=[DataRequired()])
    numero_vagao = IntegerField("Número do Vagão", validators=[InputRequired(), NumberRange(min=0)])
    modelo_vagao = StringField("Modelo do Vagão", validators=[DataRequired()])
    submit = SubmitField("Salvar")

    def validate_numero_vagao(self, field):
        """Valida se o número do vagão existe no banco de dados."""
        if not Produto.query.filter_by(numero=field.data).first():
            raise ValueError("Número do vagão não encontrado. Por favor, insira um número válido.")

    def validate_data(self, field):
        """Valida se a data está no formato correto (YYYY-MM-DD)."""
        import datetime
        try:
            datetime.datetime.strptime(field.data, '%Y-%m-%d')
        except ValueError:
            raise ValueError("Data inválida. Por favor, use o formato YYYY-MM-DD.")

class ManutencaoLocomotivaForm(FlaskForm):
    descricao = StringField("Descrição", validators=[DataRequired()])
    data = StringField("Data", validators=[DataRequired()])
    numero_locomotiva = IntegerField("Número da Locomotiva", validators=[InputRequired(), NumberRange(min=0)])
    modelo_locomotiva = StringField("Modelo da Locomotiva", validators=[DataRequired()])
    submit = SubmitField("Salvar")

    def validate_numero_locomotiva(self, field):
        """Valida se o número da locomotiva existe no banco de dados."""
        if not Produto.query.filter_by(numero=field.data).first():
            raise ValueError("Número da locomotiva não encontrado. Por favor, insira um número válido.")

    def validate_data(self, field):
        """Valida se a data está no formato correto (YYYY-MM-DD)."""
        import datetime
        try:
            datetime.datetime.strptime(field.data, '%Y-%m-%d')
        except ValueError:
            raise ValueError("Data inválida. Por favor, use o formato YYYY-MM-DD.")


    