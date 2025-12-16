from typing import Annotated, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import crud, models, schemas
from ..dependencies import get_db, get_current_user

router = APIRouter(
    prefix="/todos",
    tags=["todos"]
)

@router.post("/", response_model=schemas.Todo)
def create_todo(
    todo: schemas.TodoCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return crud.create_user_todo(db=db, todo=todo, user_id=current_user.id)

@router.get("/", response_model=List[schemas.Todo])
def read_todos(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    todos = crud.get_todos(db, skip=skip, limit=limit, owner_id=current_user.id)
    return todos
