"""Modelo de dados. Restrições tambem no banco ( unique, not null) como segurança adicional."""
from datetime import datetime, timezone

from . import db

class Vagao(db.Model):
    """Modelo de dados para um vagão."""
    modelo = db.Column(db.String(64), nullable=False)
    numero = db.Column(db.Integer, unique=True, nullable=False)
    tara = db.Column(db.Integer, nullable=False)
    data_criacao = db.Column(db.DateTime, default=datetime.now(timezone.utc), nullable=False)

    def __repr__(self):
        return f'<Vagao {self.modelo} - {self.numero}>'

class Locomotiva(db.Model):
    """Modelo de dados para uma locomotiva."""
    modelo = db.Column(db.String(64), nullable=False)
    interna_externa = db.Column(db.String(64), nullable=False)
    numero = db.Column(db.Integer, unique=True, nullable=False)
    potencia = db.Column(db.Integer, nullable=False)
    data_criacao = db.Column(db.DateTime, default=datetime.now(timezone.utc), nullable=False)

    def __repr__(self):
        return f'<Locomotiva {self.modelo} - {self.numero}>'

class ManutencaoVagao(db.Model):
    """Modelo de dados para uma manutenção de vagão."""
    id = db.Column(db.Integer, primary_key=True)
    descricao = db.Column(db.String(256), nullable=False)
    data = db.Column(db.DateTime, nullable=False)
    numero_vagao = db.Column(db.Integer, db.ForeignKey('vagao.numero'), nullable=False)
    modelo_vagao = db.Column(db.String(64), nullable=False)

    def __repr__(self):
        return f'<ManutencaoVagao {self.descricao} - {self.data}>'

class ManutencaoLocomotiva(db.Model):
    """Modelo de dados para uma manutenção de locomotiva."""
    id = db.Column(db.Integer, primary_key=True)
    descricao = db.Column(db.String(256), nullable=False)
    data = db.Column(db.DateTime, nullable=False)
    numero_locomotiva = db.Column(db.Integer, db.ForeignKey('locomotiva.numero'), nullable=False)
    modelo_locomotiva = db.Column(db.String(64), nullable=False)

    def __repr__(self):
        return f'<ManutencaoLocomotiva {self.descricao} - {self.data}>'