from database.connection import Base, engine
from database.models import User
from fastapi import FastAPI
from routers.auth import router as auth_router

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(auth_router)


@app.get("/health")
def health_check():
    return {"message":"alive"}



