import os 
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import settings

load_dotenv()

DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=settings.DB_USER,
    password=settings.DB_PASS,
    host="localhost",
    port="5432",
    database=settings.DB_NAME
)


engine = create_engine(
    DATABASE_URL,
    pool_size=5,
    max_overflow=5,
    pool_pre_ping=True
)


SessionLocal = sessionmaker(bind=engine,
                            autoflush=False,
                            expire_on_commit=False
                            )

Base = declarative_base()