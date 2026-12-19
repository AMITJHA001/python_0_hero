from sqlalchemy import Column, Integer, String, Float, DateTime, Numeric
from database import Base

class User(Base):
    #age city amount status created_at
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    first_name = Column(String(100),nullable=False)
    email = Column(String(255),nullable=False)
    age = Column(Integer,nullable=False)
    city = Column(String(100),nullable=False)
    amount = Column(Numeric(12,2),nullable=False)
    status = Column(String(100))
    created_at = Column(DateTime)