# reset_admin.py
import sys
import getpass
from werkzeug.security import generate_password_hash

# tenta importar "app" direto; se não existir, chama create_app()
try:
    from projeto.app import app
except Exception:
    from projeto.app import create_app
    app = create_app()

from projeto.extensions import db
from projeto.models import Usuario

def main():
    default_email = "admin@email.com"
    try:
        email = input(f"Email do admin [{default_email}]: ").strip() or default_email
    except KeyboardInterrupt:
        print("\nOperação cancelada.")
        sys.exit(1)

    # pede senha duas vezes
    try:
        senha = getpass.getpass("Nova senha: ")
        senha2 = getpass.getpass("Confirme a nova senha: ")
    except KeyboardInterrupt:
        print("\nOperação cancelada.")
        sys.exit(1)

    if not senha:
        print("Senha vazia. Abortando.")
        sys.exit(1)
    if senha != senha2:
        print("Senhas não conferem. Abortando.")
        sys.exit(1)

    hashed = generate_password_hash(senha)

    with app.app_context():
        admin = Usuario.query.filter_by(email=email).first()
        if admin:
            admin.senha = hashed
            db.session.commit()
            print(f"✔️ Senha atualizada para o usuário '{email}'.")
        else:
            admin = Usuario(nome="Admin", email=email, senha=hashed)
            db.session.add(admin)
            db.session.commit()
            print(f"✔️ Usuário criado: '{email}' com a senha informada.")

if __name__ == "__main__":
    main()
