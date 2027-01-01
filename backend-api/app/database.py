import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# buộc cấu hình DATABASE_URL qua biến môi trường, khong hard-code mật khẩu
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL")
if not SQLALCHEMY_DATABASE_URL:
    raise RuntimeError(
        "Missing DATABASE_URL environment variable. "
        "Please configure DATABASE_URL (e.g. mysql+pymysql://user:pass@host:3306/bangiay)."
    )

engine = create_engine(SQLALCHEMY_DATABASE_URL, pool_pre_ping=True)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()