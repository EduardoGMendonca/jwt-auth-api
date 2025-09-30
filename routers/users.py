from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from database import get_db
import crud, schemas
from auth import get_current_user

router = APIRouter(
    prefix="/users",
    tags=["users"]
)

# CRIAÇÃO DE USUÁRIO (pública)
@router.post("/", response_model=schemas.UserOut, summary="Registrar novo usuário")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email já cadastrado")
    return crud.create_user(db, user)


# LISTAGEM DE USUÁRIOS (protegida)
@router.get("/", response_model=List[schemas.UserOut], summary="Listar todos os usuários (protegido)")
def list_users(db: Session = Depends(get_db), current_user: schemas.UserOut = Depends(get_current_user)):
    return crud.get_users(db)


# ROTA DO USUÁRIO LOGADO (protegida)
@router.get("/me", response_model=schemas.UserOut, summary="Informações do usuário logado")
def read_users_me(current_user: schemas.UserOut = Depends(get_current_user)):
    return current_user