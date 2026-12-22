from fastapi import FastAPI, Depends
from database import engine, Base, get_db
import models
from sqlalchemy.orm import Session
from typing import Annotated
from models import Todo
from schemas import TodoCreate, TodoUpdate, TodoResponse
from fastapi import HTTPException
from fastapi.responses import JSONResponse
from auth import router as auth_router
from auth import get_current_user


app = FastAPI()

app.include_router(auth_router)

db_dependency = Annotated[Session, Depends(get_db)]
current_user_dependency = Annotated[models.User, Depends(get_current_user)]


@app.get("/todos", response_model=list[TodoResponse])
def get_todos(
    db: db_dependency,
    current_user: current_user_dependency
):
    return db.query(Todo).filter(Todo.owner_id == current_user.id).all()


@app.post("/todos", response_model=TodoResponse, status_code=201)
def create_todo(
    todo: TodoCreate, 
    db: db_dependency,
    current_user: current_user_dependency
):
    new_todo = Todo(**todo.model_dump(), owner_id=current_user.id)

    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return new_todo


@app.get("/todos/{todo_id}", response_model=TodoResponse)
def get_specific_todo(
    todo_id: int, 
    db: db_dependency,
    current_user: current_user_dependency
):
    todo = (
        db.query(Todo)
        .filter(
            Todo.id == todo_id,
            Todo.owner_id == current_user.id
        )
        .first()
    )

    if not todo:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    return todo


@app.put("/todos/{todo_id}", response_model=TodoResponse)
def update_todo(
    todo_id: int,
    todo_data: TodoUpdate,
    db: db_dependency
):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    update_data = todo_data.model_dump()

    for key, value in update_data.items():
        setattr(todo, key, value)

    db.commit()
    db.refresh(todo)

    return todo

@app.patch("/todos/{todo_id}", response_model=TodoResponse)
def patch_todo(
    todo_id: int,
    todo_data: TodoUpdate,
    db: db_dependency,
    current_user: current_user_dependency
):
    todo = (
        db.query(Todo)
        .filter(
            Todo.id == todo_id,
            Todo.owner_id == current_user.id
        )
        .first()
    )
    if not todo:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    update_data = todo_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(todo, key, value)

    db.commit()
    db.refresh(todo)

    return todo


@app.delete("/todos/{todo_id}", status_code=204)
def delete_todo(
    todo_id: int,
    db: db_dependency,
    current_user: current_user_dependency
):
    todo = (
        db.query(Todo)
        .filter(
            Todo.id == todo_id,
            Todo.owner_id == current_user.id
        )
        .first()
    )
    if not todo:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    db.delete(todo)
    db.commit()

    return JSONResponse(
        status_code=204,
        content={"message": "Todo deleted successfully"}
    )



@app.get("/version")
def get_version():
    return {
        "application": "My FastAPI",
        "version": "2.0"
    }
