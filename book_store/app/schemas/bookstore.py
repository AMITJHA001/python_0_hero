from pydentic import BaseModel, EmailStr, Field, model_validator

class Bookstore(BaseModel):

    store_name:str = Field(min_length=3, max_length=100)
    owner_name:str