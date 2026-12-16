from fastapi import FastAPI


app = FastAPI()


@app.get('/health')
def welcome():
    return "live"


