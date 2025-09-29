from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required
from projeto.models import Doador
from projeto.extensions import db

bp = Blueprint("doadores", __name__, url_prefix="/doadores")

@bp.route("/")
@login_required
def listar():
    doadores = Doador.query.all()
    return render_template("doadores.html", doadores=doadores)

@bp.route("/novo", methods=["POST"])
@login_required
def novo():
    nome = request.form["nome"]
    email = request.form["email"]
    telefone = request.form["telefone"]
    endereco = request.form.get("endereco")

    doador = Doador(nome=nome, email=email, telefone=telefone, endereco=endereco)
    db.session.add(doador)
    db.session.commit()
    return redirect(url_for("doadores.listar"))

@bp.route("/editar/<int:id>", methods=["GET", "POST"])
@login_required
def editar(id):
    doador = Doador.query.get_or_404(id)
    if request.method == "POST":
        doador.nome = request.form["nome"]
        doador.email = request.form["email"]
        doador.telefone = request.form["telefone"]
        doador.endereco = request.form.get("endereco")
        db.session.commit()
        return redirect(url_for("doadores.listar"))
    return render_template("editar_doador.html", doador=doador)

@bp.route("/excluir/<int:id>", methods=["POST"])
@login_required
def excluir(id):
    doador = Doador.query.get_or_404(id)
    db.session.delete(doador)
    db.session.commit()
    return redirect(url_for("doadores.listar"))
