"""Rotas. Consultas usam o ORM (parametrizadas) para evitar SQL Injection."""
from flask import Blueprint, abort, current_app, flash, redirect, render_template, request, url_for
from sqlalchemy.exc import IntegrityError

from .. import db
from .forms import VagaoForm, LocomotivaForm
from .models import Vagao, Locomotiva

bp = Blueprint("vagão", __name__)


@bp.route("/vagoes")
def listar_vagoes():
    """Lista todos os vagões cadastrados, com paginação."""
    busca = request.args.get("busca", "").strip()
    page = request.args.get("page", 1, type=int)

    consulta = Vagao.query
    if busca:
        consulta = consulta.filter(Vagao.modelo.ilike(f"%{busca}%")|Vagao.numero.ilike(f"%{busca}%"))

    pagination = Vagao.query.order_by(Vagao.data_criacao.desc()).paginate(
        page, per_page=current_app.config["ITEMS_PER_PAGE"], error_out=False
    )
    return render_template("listar.html", pagination=pagination, vagões=pagination.items)

@bp.route("/vagao/novo", methods=["GET", "POST"])
def adicionar_vagao():
    """Adiciona um novo vagão ao banco de dados."""
    form = VagaoForm()
    if form.validate_on_submit():
        novo_vagao = Vagao(modelo=form.modelo.data, numero=form.numero.data, tara=form.tara.data)
        db.session.add(novo_vagao)
        try:
            db.session.commit()
            flash("Vagão adicionado com sucesso!", "success")
            return redirect(url_for("vagão.listar"))
        except IntegrityError:
            db.session.rollback()
            flash("Erro: Número do vagão já cadastrado.", "danger")
    return render_template("adicionar.html", form=form)


@bp.route("/locomotivas")
def listar_locomotivas():
    """Lista todas as locomotivas cadastradas, com paginação."""
    busca = request.args.get("busca", "").strip()
    page = request.args.get("page", 1, type=int)

    consulta = Locomotiva.query
    if busca:
        consulta = consulta.filter(Locomotiva.modelo.ilike(f"%{busca}%")|Locomotiva.numero.ilike(f"%{busca}%"))

    pagination = Locomotiva.query.order_by(Locomotiva.data_criacao.desc()).paginate(
        page, per_page=current_app.config["ITEMS_PER_PAGE"], error_out=False
    )
    return render_template("listar_locomotivas.html", pagination=pagination, locomotivas=pagination.items)


@bp.route("/locomotiva/nova", methods=["GET", "POST"])
def adicionar_locomotiva():
    """Adiciona uma nova locomotiva ao banco de dados."""
    form = LocomotivaForm()
    if form.validate_on_submit():
        nova_locomotiva = Locomotiva(
            modelo=form.modelo.data,
            interna_externa=form.interna_externa.data,
            numero=form.numero.data,
            potencia=form.potencia.data
        )
        db.session.add(nova_locomotiva)
        try:
            db.session.commit()
            flash("Locomotiva adicionada com sucesso!", "success")
            return redirect(url_for("locomotiva.listar"))
        except IntegrityError:
            db.session.rollback()
            flash("Erro: Número da locomotiva já cadastrado.", "danger")
    return render_template("adicionar_locomotiva.html", form=form)