
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from app.config import settings


# =========================
# Database URL
# =========================
DATABASE_URL = settings.DATABASE_URL


# =========================
# Engine (SAFE VERSION)
# =========================
connect_args = {}

if "sqlite" in DATABASE_URL:
    connect_args = {"check_same_thread": False}

    engine = create_engine(
        DATABASE_URL,
        echo=bool(settings.DEBUG),
        connect_args=connect_args,
    )
else:
    engine = create_engine(
        DATABASE_URL,
        echo=bool(settings.DEBUG),
        pool_pre_ping=True,   # ✅ prevents stale connections
    )


# =========================
# Session
# =========================
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


# =========================
# Base
# =========================
Base = declarative_base()


# =========================
# Dependency
# =========================
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()