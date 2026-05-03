from sqlalchemy.orm import Session
from app.models.user import User

def get_by_email(db:Session, email:str) -> User:
    return db.query(User).filter(User.email == email).first()

def get_by_id(db:Session, user_id:int) -> User:
    return db.query(User).filter(User.id == user_id).first()

def create_user(db:Session, email:str, hashed_password:str, role:str = "CUSTOMER") -> User:
    user = User(email=email,password=hashed_password, role=role)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user