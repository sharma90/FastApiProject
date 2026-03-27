from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models, crud, schemas
from models import AppException,AppException2
from exceptionHandler import register_exception_handlers

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

register_exception_handlers(app)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/users", response_model=list[schemas.UserResponse])
def get_users(db: Session = Depends(get_db)):
    return crud.get_users(db)

@app.post("/users", response_model=schemas.UserResponse)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db, user)

@app.get("/fetchUserById/{id}", response_model=schemas.UserResponse)
def get_users(id: int,db: Session = Depends(get_db)):
    #  try:
    #     x = int("1")
    #  except ValueError as e:
    #     raise AppException2("User not found", 404)
                
        
     return crud.get_users_By_Id(db,id)
