from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

from pydantic import BaseModel

Base = declarative_base()

class User(Base):
    __tablename__ = "users1"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)



class AppException(Exception):
    def __init__(self, message: str, status_code: int):
        self.message = message
        self.status_code = status_code  

class AppException2(Exception):
    def __init__(self, message: str, status_code: int):
        self.message = message
        self.status_code = status_code         