from pydentic import BaseModel, EmailStr, Field, model_validator


class User(BaseModel):
    name:str
    phone_number:str
    password:str = Field(min_length=8)
    