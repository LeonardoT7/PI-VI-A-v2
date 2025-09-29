from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required, current_user
from projeto.models import Doacao
from projeto.extensions import db
from datetime import date

bp = Blueprint("doacoes", __name__, url_prefix="/doacoes")

@bp.route("/")
@login_required
def listar():
    doacoes = Doacao.query.all()
    return render_template("doacoes.html", doacoes=doacoes)

@bp.route("/nova", methods=["POST"])
@login_required
def nova():
    id_doador = request.form["id_doador"]
    valor_total = request.form["valor_total"]

    doacao = Doacao(
        data=date.today(),
        valor_total=valor_total,
        id_doador=id_doador,
        id_usuario=current_user.id
    )
    db.session.add(doacao)
    db.session.commit()
    return redirect(url_for("doacoes.listar"))

@bp.route("/editar/<int:id>", methods=["GET", "POST"])
@login_required
def editar(id):
    doacao = Doacao.query.get_or_404(id)
    if request.method == "POST":
        doacao.valor_total = request.form["valor_total"]
        db.session.commit()
        return redirect(url_for("doacoes.listar"))
    return render_template("editar_doacao.html", doacao=doacao)

@bp.route("/excluir/<int:id>", methods=["POST"])
@login_required
def excluir(id):
    doacao = Doacao.query.get_or_404(id)
    db.session.delete(doacao)
    db.session.commit()
    return redirect(url_for("doacoes.listar"))
