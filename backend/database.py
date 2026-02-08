"""from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# URL de conexão com PostgreSQL
DATABASE_URL = "postgresql://user:password@localhost/dental"

# Criar engine de conexão
engine = create_engine(DATABASE_URL)

# Criar sessão para manipular o banco
SessionLocal = sessionmaker(bind=engine)

# Base para criar models
Base = declarative_base()
"""
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///./database.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

