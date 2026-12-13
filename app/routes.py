"""Rotas. Consultas usam o ORM (parametrizadas) para evitar SQL Injection."""
from flask import Blueprint, abort, current_app, flash, redirect, render_template, request, url_for
from sqlalchemy.exc import IntegrityError

from .init import db
from .froms import VagaoForm, LocomotivaForm, ManutencaoVagaoForm, ManutencaoLocomotivaForm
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

@bp.route("/vagao/<int:numero_vagao>/editar", methods=["GET", "POST"])
def editar_vagao(numero_vagao):
    """Edita um vagão existente no banco de dados."""
    vagao = Vagao.query.filter_by(numero=numero_vagao).first_or_404()
    form = VagaoForm(obj=vagao)
    if form.validate_on_submit():
        vagao.modelo = form.modelo.data
        vagao.numero = form.numero.data
        vagao.tara = form.tara.data
        try:
            db.session.commit()
            flash("Vagão atualizado com sucesso!", "success")
            return redirect(url_for("vagão.listar"))
        except IntegrityError:
            db.session.rollback()
            flash("Erro: Número do vagão já cadastrado.", "danger")
    return render_template("editar.html", form=form, vagao=vagao)

@bp.route("/vagao/<int:numero_vagao>/excluir", methods=["POST"])
def excluir_vagao(numero_vagao):
    """Exclui um vagão do banco de dados."""
    vagao = Vagao.query.filter_by(numero=numero_vagao).first_or_404()
    db.session.delete(vagao)
    db.session.commit()
    flash("Vagão excluído com sucesso!", "success")
    return redirect(url_for("vagão.listar"))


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

@bp.route("/locomotiva/<int:numero_locomotiva>/editar", methods=["GET", "POST"])
def editar_locomotiva(numero_locomotiva):
    """Edita uma locomotiva existente no banco de dados."""
    locomotiva = Locomotiva.query.filter_by(numero=numero_locomotiva).first_or_404()
    form = LocomotivaForm(obj=locomotiva)
    if form.validate_on_submit():
        locomotiva.modelo = form.modelo.data
        locomotiva.interna_externa = form.interna_externa.data
        locomotiva.numero = form.numero.data
        locomotiva.potencia = form.potencia.data
        try:
            db.session.commit()
            flash("Locomotiva atualizada com sucesso!", "success")
            return redirect(url_for("locomotiva.listar"))
        except IntegrityError:
            db.session.rollback()
            flash("Erro: Número da locomotiva já cadastrado.", "danger")
    return render_template("editar_locomotiva.html", form=form, locomotiva=locomotiva)

@bp.route("/locomotiva/<int:numero_locomotiva>/excluir", methods=["POST"])
def excluir_locomotiva(numero_locomotiva):
    """Exclui uma locomotiva do banco de dados."""
    locomotiva = Locomotiva.query.filter_by(numero=numero_locomotiva).first_or_404()
    db.session.delete(locomotiva)
    db.session.commit()
    flash("Locomotiva excluída com sucesso!", "success")
    return redirect(url_for("locomotiva.listar"))

@bp.route("/manutencao/vagao/<int:numero_vagao>/nova", methods=["GET", "POST"])
def adicionar_manutencao_vagao(numero_vagao):
    """Adiciona uma nova manutenção para um vagão específico."""
    vagao = Vagao.query.filter_by(numero=numero_vagao).first_or_404()
    form = ManutencaoVagaoForm()
    if form.validate_on_submit():
        manutencao = ManutencaoVagaoForm(
            descricao=form.descricao.data,
            data=form.data.data,
            numero_vagao=vagao.numero,
            modelo_vagao=vagao.modelo
        )
        db.session.add(manutencao)
        db.session.commit()
        flash("Manutenção do vagão adicionada com sucesso!", "success")
        return redirect(url_for("vagão.listar"))
    return render_template("adicionar_manutencao_vagao.html", form=form, vagao=vagao)

@bp.route("/manutencao/locomotiva/<int:numero_locomotiva>/nova", methods=["GET", "POST"])
def adicionar_manutencao_locomotiva(numero_locomotiva):
    """Adiciona uma nova manutenção para uma locomotiva específica."""
    locomotiva = Locomotiva.query.filter_by(numero=numero_locomotiva).first_or_404()
    form = ManutencaoLocomotivaForm()
    if form.validate_on_submit():
        manutencao = ManutencaoLocomotivaForm(
            descricao=form.descricao.data,
            data=form.data.data,
            numero_locomotiva=locomotiva.numero,
            modelo_locomotiva=locomotiva.modelo
        )
        db.session.add(manutencao)
        db.session.commit()
        flash("Manutenção da locomotiva adicionada com sucesso!", "success")
        return redirect(url_for("locomotiva.listar"))
    return render_template("adicionar_manutencao_locomotiva.html", form=form, locomotiva=locomotiva)

@bp.route("/manutencao/vagao/<int:numero_vagao>/historico")
def historico_manutencao_vagao(numero_vagao):
    """Exibe o histórico de manutenções de um vagão específico."""
    vagao = Vagao.query.filter_by(numero=numero_vagao).first_or_404()
    manutencoes = ManutencaoVagaoForm.query.filter_by(numero_vagao=vagao.numero).order_by(ManutencaoVagaoForm.data.desc()).all()
    return render_template("historico_manutencao_vagao.html", vagao=vagao, manutencoes=manutencoes)

@bp.route("/manutencao/locomotiva/<int:numero_locomotiva>/historico")
def historico_manutencao_locomotiva(numero_locomotiva):
    """Exibe o histórico de manutenções de uma locomotiva específica."""
    locomotiva = Locomotiva.query.filter_by(numero=numero_locomotiva).first_or_404()
    manutencoes = ManutencaoLocomotivaForm.query.filter_by(numero_locomotiva=locomotiva.numero).order_by(ManutencaoLocomotivaForm.data.desc()).all()
    return render_template("historico_manutencao_locomotiva.html", locomotiva=locomotiva, manutencoes=manutencoes)