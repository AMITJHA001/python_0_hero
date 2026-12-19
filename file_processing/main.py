import os
from pathlib import Path
from fastapi import FastAPI, File, UploadFile, APIRouter, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import insert
from sqlalchemy.exc import SQLAlchemyError
from database import SessionLocal
from models import User
import shutil
import csv
import uuid




app = FastAPI()
DIR = 'uploads'

os.makedirs(DIR,exist_ok=True)



def insert_batch(records):
     db = SessionLocal()
     print(records)
     try:
        db.execute(insert(User),records)
        db.commit()
     except SQLAlchemyError:
        db.rollback()
        raise
     finally:
         db.close()

        


def validate_record(data):
     pass



def open_file(file_path, size):

    with open(file_path,'r') as data:
        reader =  csv.DictReader(data)
        batch = []
        for row in  reader:
            validate_record(row)
            data = {
                 "first_name":row['first_name'],
                 "email":row['email'],
                 "age":row['age'],
                 "city":row['city'],
                 "amount":row['amount'],
                 "status":row['status']
            }

            batch.append(data)
            if len(batch) == size:
                    insert_batch(batch)
                    yield batch
                    batch = []
        if batch:
             yield batch


def consume_file(file_path):
    count = 0
    for index , file in enumerate(open_file(file_path,100)):
        count +=1
    return {"File Count": count }




@app.get("/health")
def health_check():
    return {"status":"working!"}


@app.post("/upload")
async def upload_csv(file:UploadFile = File(...)):
     if not file.filename.endswith('.csv'):
            raise HTTPException(
                 status_code=400,
                 detail="Only .csv file is allowed"
            )
     new_filename = f"{uuid.uuid4()}.csv"
     filepath = os.path.join(DIR,new_filename)
     
     try:
        with open(filepath,"wb") as buffer:
            shutil.copyfileobj(
            file.file,
            buffer
        )
        result = consume_file(filepath)
        Path.unlink(filepath)
        return {"message":"CSV uploaded successfully!","filename":file.filename, "count":result }
     except Exception as e:
            print(e)
     finally:
         await file.close()


