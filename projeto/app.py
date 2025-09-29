from flask import Flask
from config import Config
from projeto.extensions import db, login_manager

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Inicializa extensões
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    # Importa modelos dentro do contexto
    with app.app_context():
        from projeto import models
        db.create_all()

    # Importa e registra os blueprints
    from projeto.controllers import auth_controller, doador_controller, doacao_controller
    app.register_blueprint(auth_controller.bp)
    app.register_blueprint(doador_controller.bp)
    app.register_blueprint(doacao_controller.bp)

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
