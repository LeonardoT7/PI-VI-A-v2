from projeto.extensions import db
from flask_login import UserMixin

class Usuario(UserMixin, db.Model):
    __tablename__ = "usuarios"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    senha_hash = db.Column(db.String(200), nullable=False)
    perfil = db.Column(db.String(50), default="Administrador")

    doacoes = db.relationship("Doacao", backref="usuario", lazy=True)

class Doador(db.Model):
    __tablename__ = "doadores"
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    telefone = db.Column(db.String(20))
    email = db.Column(db.String(120), unique=True)
    endereco = db.Column(db.String(200))

    doacoes = db.relationship("Doacao", backref="doador", lazy=True)

class Doacao(db.Model):
    __tablename__ = "doacoes"
    id = db.Column(db.Integer, primary_key=True)
    data = db.Column(db.Date, nullable=False)
    valor_total = db.Column(db.Float)

    id_doador = db.Column(db.Integer, db.ForeignKey("doadores.id"), nullable=False)
    id_usuario = db.Column(db.Integer, db.ForeignKey("usuarios.id"), nullable=False)

    itens = db.relationship("ItemDoacao", backref="doacao", lazy=True)

class ItemDoacao(db.Model):
    __tablename__ = "itens_doacao"
    id = db.Column(db.Integer, primary_key=True)
    descricao = db.Column(db.String(200))
    quantidade = db.Column(db.Integer)

    id_doacao = db.Column(db.Integer, db.ForeignKey("doacoes.id"), nullable=False)
