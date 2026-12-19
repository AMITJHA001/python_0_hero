import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text, URL
from sqlalchemy.orm import sessionmaker, declarative_base

load_dotenv()

#DATABASE_URL = f"postgresql+psycopg://{os.getenv('db_user')}:{os.getenv('db_pass')}@localhost:5432/{os.getenv('db_name')}"

DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=os.getenv('db_user'),
    password=os.getenv('db_pass'),
    host="localhost",
    port="5432",
    database=os.getenv('db_name')
)

engine = create_engine(
    DATABASE_URL,
    echo=False,
    pool_pre_ping=True
)




sessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)


Base = declarative_base()

# def get_db():
#     db = sessionLocal()

#     try:
#         yield db
#     finally:
#         db.close()

# session = sessionLocal()
# try:
#     with engine.connect() as connection:
#         connection.execute(text('SELECT 1'))
#         print("Database connected successfully!")
# except Exception as e:
#     print(f"Database connection failed: {e}")
#     raise RuntimeError("Unable to connect to database") from e