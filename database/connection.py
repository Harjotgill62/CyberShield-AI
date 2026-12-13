from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from backend.config import get_settings, ROOT

settings = get_settings()
url = settings.database_url
if url.startswith("sqlite:///") and not url.startswith("sqlite:////"):
    db_file = (ROOT / url.replace("sqlite:///", "", 1)).resolve()
    db_file.parent.mkdir(parents=True, exist_ok=True)
    url = f"sqlite:///{db_file.as_posix()}"

engine = create_engine(url, connect_args={"check_same_thread": False} if url.startswith("sqlite") else {}, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

class Base(DeclarativeBase):
    pass

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    import database.models  # register tables
    Base.metadata.create_all(bind=engine)
