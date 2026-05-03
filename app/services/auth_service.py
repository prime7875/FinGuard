from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.repositories.user_repo import get_by_email, create_user
from app.core.security import verify_password, create_access_token, create_refresh_token, hash_password

def login(db:Session, email:str, password: str) -> dict:
    user = get_by_email(db, email)

    if not user:
        raise HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    if not verify_password(password, user.password):
        raise HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    access_token = create_access_token({"user_id":user.id,"role":user.role})
    refresh_token = create_refresh_token({"user_id":user.id,"role":user.role})

    return {
        "access_token":access_token,
        "refresh_token":refresh_token,
        "role":user.role
    }


def register(db:Session, email:str, password:str, role:str="CUSTOMER"):
    existing = get_by_email(db, email)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    hashed = hash_password(password)
    return create_user(db, email, hashed, role)