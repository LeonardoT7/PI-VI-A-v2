from projeto.app import app
from projeto.extensions import db
from projeto.models import Usuario
from werkzeug.security import generate_password_hash

with app.app_context():
    # Cria as tabelas se não existirem
    db.create_all()
    print("✔️ Tabelas criadas/verificadas.")

    # Verifica se já existe admin
    admin = Usuario.query.filter_by(email="admin@doacoes.com").first()

    if not admin:
        # Cria admin caso não exista
        admin = Usuario(
            nome="Admin",
            email="admin@doacoes.com",
            senha_hash=generate_password_hash("senha123"),
            perfil="Administrador"
        )
        db.session.add(admin)
        db.session.commit()
        print("👤 Usuário administrador criado (email: admin@doacoes.com | senha: senha123)")
    else:
        # Atualiza a senha para garantir que está correta
        admin.senha_hash = generate_password_hash("senha123")
        db.session.commit()
        print("🔑 Senha do administrador redefinida para 'senha123'")
