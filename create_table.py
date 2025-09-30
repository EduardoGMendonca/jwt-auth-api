from database import engine, Base, SessionLocal, get_db
import models
from utils import get_password_hash

def init_db():
    print("Criando tabelas (se não existirem)...")
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        admin_email = "admin@example.com"
        admin = db.query(models.User).filter(models.User.email == admin_email).first()
        if not admin:
            print(f"Criando usuário de exemplo: {admin_email} / senha: adminpass")
            admin_user = models.User(
                email=admin_email,
                full_name="Admin Example",
                hashed_password=get_password_hash("adminpass"),
                is_superuser=True,
                is_active=True
            )
            db.add(admin_user)
            db.commit()
        else:
            print("Usuário admin já existe — pulando criação.")
    finally:
        db.close()
    print("Banco inicializado.")

if __name__ == "__main__":
    init_db()
    print("Tabelas criadas.")