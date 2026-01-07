from app.db.session import engine
from app.db.base import Base
from app.models.user import User # noqa: F401

# важно: импортируем модели, чтобы они зарегистрировались
from app.models import Plugin  # noqa: F401


def init_db() -> None:
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    init_db()
    print("✅ Database initialized: tables created")
