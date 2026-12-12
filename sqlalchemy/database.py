import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text, URL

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
    echo=False
)


# with engine.connect() as connection:
#     result = connection.execute(text("SELECT current_database()"))
#     print(result.scalar())