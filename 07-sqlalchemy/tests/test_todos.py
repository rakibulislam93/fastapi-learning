from tests.test_main import client
from auth import get_current_user
from main import app
from models import User, Todo
from database import SessionLocal

def override_get_current_user():
    return User(
        id=1,
        username="testuser",
    )

app.dependency_overrides[get_current_user] = override_get_current_user


def test_todo():
    db = SessionLocal()

    # remove any existing test todo with id 99
    existing_todo = db.query(Todo).filter(Todo.id == 99).first()
    if existing_todo:
        db.delete(existing_todo)
        db.commit()

    todo = Todo(
        id=99,
        title="Test Todo",
        description="This is a test todo.",
        priority=1,
        completed=False,
        owner_id=1
    )
    db.add(todo)
    db.commit()



def test_read_todos():
    response = client.get("/todos")
    assert response.status_code == 200


def test_read_specific_todo():
    response = client.get("/todos/99")
    assert response.status_code == 200
    assert response.json()["title"] == "Test Todo"


def test_todo_not_found():
    response = client.get("/todos/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Todo not found"


def test_create_todo():
    db = SessionLocal()

    db.query(Todo).filter(Todo.id == 0).delete()
    db.commit()

    request_data = {
        "id": 0,
        "title": "New Test Todo",
        "description": "This is a new test todo.",
        "priority": 2,
        "completed": False
    }
    response = client.post("/todos", json=request_data)
    assert response.status_code == 201
    assert response.json()["title"] == "New Test Todo"


def test_update_todo():

    request_data = {
        "title": "Updated Test Todo",
    }
    response = client.patch("/todos/99", json=request_data)
    assert response.status_code == 200




def test_delete_todo():
    response = client.delete("/todos/99")
    assert response.status_code == 204









































