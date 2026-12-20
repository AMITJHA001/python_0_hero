from fastapi import FastAPI, Query, Body
from pydantic import BaseModel, Field
from typing import Annotated



app = FastAPI()

class User(BaseModel):
    name:str
    age:int
    city:int

@app.post('/task')
def task(user:User):
    return user.model_dump()


class Employee(BaseModel):
    name:str 
    age:int 
    department:str = "IT"
    salary:float = 30000
    is_active:bool = True


@app.post("/employees")
def add_emp(employee:Employee):

    return employee.model_dump_json()


"""| Field | Type | Validation |
|---|---|---|
| name | str | 3–50 characters |
| price | float | Greater than 0 |
| quantity | int | Minimum 1 |
| category | str | Default "General" |
| description | str | Maximum 200 characters |
"""

class Product(BaseModel):
    name:str = Field(max_length=50, min_length=3)
    price:float = Field(gt=0)
    quantity:int = Field(ge=1)
    category:str = Field(default="General")
    description:str | None =  Field(max_length=200)


@app.post("/products")
def add_product(product:Product):
    return product.model_dump()



# Annotated

class test():
    name:Annotated[str, 'Employee name']
    age:Annotated[int,'Employee age']
    salary:Annotated[float, 'Employee salary']
    is_active:Annotated[bool, 'Account status']



@app.get("/task")
def get_task(name:Annotated[str, Query(max_length=30, min_length=2)]):

    return name


# class product():
#     limit:Annotated[int, Field(ge=1, le=100)]
#     offset:Annotated[int, Field(default=0)]
#     search:Annotated[str, Field()]

@app.get("/products")
def get_product(limit:Annotated[int, Query(ge=1, le=100)] = 10,
                offset:Annotated[int, Query(ge=0)] = 0,
                search:Annotated[str, Query(min_length=3)] = None
                ):
            return {
                 "limit":limit,
                 "offset":offset,
                 "search":search
            }

@app.get("/product/{product_id}")
def find_product(product_id:Annotated[int,'Product_id is required!'],
                 version:Annotated[int,'Version is required!']):

     return {
          "product_id":product_id,
          "version":version
     }


#Anotated and Body

@app.post("/payments")
def get_payment(amount:Annotated[float,Body(...,gt=0)], 
                currency:Annotated[str,Body(le=3,ge=3),
                payment_method:Annotated[str,Body(ge=3)]],
                is_verified:Annotated[bool,Body(default=False)]):

     
     
     return {
          "amount":amount,
          "currency":currency,
          "payment_method":payment_method,
          "is_verfied":is_verified
     }