from sqlalchemy.orm import Session
from models import User
from schemas import UserCreate
from models import AppException

def get_users(db: Session):
    return db.query(User).all()

def create_user(db: Session, user: UserCreate):
    db_user = User(name=user.name)   # ✅ convert schema/DTO → Entity
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_users_By_Id(db: Session, id: int):
     return db.query(User).filter(User.id == id).first()