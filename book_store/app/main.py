from fastapi import FastAPI, Request, Depends
import time
from datetime import timedelta
from app.database.config import engine
from sqlalchemy import text
from sqlalchemy.orm import Session

from contextlib import asynccontextmanager
from app.database.dependencies import get_db

@asynccontextmanager
async def lifespan(app:FastAPI):
        # Startup
        try:
            with engine.connect() as connection:
                connection.execute(text("SELECT 1"))

            print("Database connected successfully!")

        except Exception as e:
            print(f"Database connection failed: {e}")
            raise RuntimeError("Application startup failed: Database unavailable") from e

        yield

# Shutdown
engine.dispose()
print("Application shutdown completed")


app = FastAPI(lifespan=lifespan)

@app.middleware("http")
async def excution_time_calculator(request: Request,call_next):
    start = time.perf_counter()
    try:
        response = await call_next(request)
        time.sleep(10)
        return response
    finally:
        end = time.perf_counter()
        excution_time = end - start

        print(
            f"{request.method} {request.url.path}"
            f"Excution Time: {timedelta(seconds=excution_time)}"
        )


@app.get('/health')
def welcome():
    return "live"


@app.get("/books")
def get_books(db:Session = Depends(get_db)):

     return {"message":"Database session injected successfully"}
