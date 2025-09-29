import os
basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or "chave-secreta-aqui"
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(basedir, "doacoes.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
