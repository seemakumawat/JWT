from sqlalchemy.orm import Session
from models import User
from schemas import UserCreate

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def create_user(db: Session, user: UserCreate):
    db_user = User(username=user.username, email=user.email, hash_password=user.hash_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_id(db: Session, user_id: int):
    # Changed filter from User.email to User.id
    return db.query(User).filter(User.id == user_id).first()