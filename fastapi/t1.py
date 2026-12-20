from fastapi import FastAPI, Body


app = FastAPI()

@app.get('/users/{user_id}')
def get_record(user_id:str):
    return {"user_id":user_id}

@app.get('/products')
def get_query(category:str, limit:int):
    return {"category":category, "limit":limit}

@app.post("/users")
def getPost(name:str = Body(...), age:int = Body(...)):
    return {
        "message":"User received",
        "data":{
            "name":"Amit",
            "age":29
        }
    }

@app.post('/register')
def register(name:str = Body(..., min_length=2,max_length=20),
             email:str = Body(...,max_length=20),
             age:str = Body(...,max_digits=3,gt=0,lt=150),
             city:str = Body(...),
             is_active:str = Body(default=True)) -> dict:

    return {
        "name":name,
        "email":email,
        "age":age,
        "city":city,
        "is_active":is_active
    }
    

@app.post('/task')
def task(name:str =Body(...,ge=3)
         ,age:int=Body(...,ge=18,le=60)
         ,salary:float=Body(..., gt=0)
         ,city:str=Body(None,default="Hyderabad"),
          is_active:bool=Body(None,default=True)) -> dict:
    return {"name":name,
            "age":age,
            "salary":salary,
            "city":city,
            "is_active":is_active}
    
