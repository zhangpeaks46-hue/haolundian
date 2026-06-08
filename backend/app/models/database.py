import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.config.settings import settings

# 根据数据库 URL 判断是否使用 SQLite
database_url = settings.DATABASE_URL

if database_url.startswith("sqlite"):
    # SQLite 配置
    engine = create_engine(
        database_url, connect_args={"check_same_thread": False}
    )
else:
    # 其他数据库（如 PostgreSQL）
    engine = create_engine(database_url)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()