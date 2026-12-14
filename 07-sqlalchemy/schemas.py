from pydantic import BaseModel, Field

class TodoCreate(BaseModel):
    title: str
    description: str = Field(default="", max_length=300)
    priority: int = Field(ge=1, le=6)


class TodoUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    priority: int | None = None
    completed: bool | None = None



class TodoResponse(BaseModel):
    id: int
    title: str
    description: str
    priority: int
    completed: bool


class UserCreate(BaseModel):
    username: str
    email: str
    full_name: str | None = None
    password: str


class UserUpdate(BaseModel):
    email: str | None = None
    full_name: str | None = None
    phone_number: str | None = None


class UserLogin(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    full_name: str | None = None
    is_active: bool
    phone_number: str | None = None


class ChangePassword(BaseModel):
    old_password: str
    new_password: str