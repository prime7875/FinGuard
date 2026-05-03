from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db 
from app.schemas.auth import LoginRequest, TokenResponse, RegisterRequest
from app.schemas.user import UserOut
from app.services.auth_service import login, register

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login", response_model=TokenResponse)
def login_route(payload: LoginRequest, db:Session = Depends(get_db)):
    return login(db, payload.email, payload.password)

@router.post("/register", response_model=UserOut)
def register_route(payload:RegisterRequest, db:Session=Depends(get_db)):
    return register(db,payload.email,payload.password,payload.role)