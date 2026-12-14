from fastapi import APIRouter, Depends
from schemas import UserCreate
from fastapi import HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from database import get_db
from typing import Annotated
from models import User
from pwdlib import PasswordHash
import jwt
from schemas import UserLogin, UserResponse, UserUpdate,ChangePassword
from fastapi.security import OAuth2PasswordBearer
from jwt.exceptions import InvalidTokenError
from schemas import UserResponse


SECRET_KEY = "rakib@@@$$$"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
from datetime import datetime, timedelta, timezone
db_dependency = Annotated[Session, Depends(get_db)]

password_hash = PasswordHash.recommended()

def hash_password(password: str):
    return password_hash.hash(password)

def verify_password(
    plain_password: str,
    hashed_password: str
):
    return password_hash.verify(plain_password, hashed_password)



def authenticate_user(
    username: str,
    password: str,
    db
):
    user = db.query(User).filter(User.username == username).first()
    if not user:
        return False

    if not verify_password(password, user.hashed_password):
        return False

    return user


auth_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(
    db: db_dependency,
    token: str = Depends(auth_scheme)
):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("sub")

        if not user_id:
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )

        user = db.query(User).filter(User.id == int(user_id)).first()
        if not user:
            raise HTTPException(
                status_code=401,
                detail="User not found"
            )

        return user

    except (InvalidTokenError, ValueError, TypeError):
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )


def create_access_token(data: dict):
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update({"exp": expire})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


router = APIRouter(
    prefix="/auth",
    tags=["auth"],
)


@router.post("/register")
def register_user(
    user: UserCreate,
    db: db_dependency
):
    # Check if the username or email already exists
    existing_user = db.query(User).filter(
        (User.username == user.username) | (User.email == user.email)
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Username or email already exists"
        )

   
    hashed_password = hash_password(user.password)

    # Create a new user instance
    new_user = User(
        username=user.username,
        email=user.email,
        full_name=user.full_name,
        hashed_password=hashed_password
    )

    # Add the new user to the database
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    access_token = create_access_token(
        data={
            "sub" : str(new_user.id),
        }
    )

    return JSONResponse(
        status_code=201,
        content={
            "message": "User registered successfully",
            "access_token": access_token,
            "token_type": "bearer"
        }
    )


@router.post("/login")
def user_login(
    user: UserLogin,
    db: db_dependency
):
    # check user authentication
    user = authenticate_user(user.username, user.password, db)
    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    access_token = create_access_token(
        data={
            "sub": str(user.id),
        }
    )

    return JSONResponse(
        status_code=200,
        content={
            "message": "Login successful",
            "access_token": access_token,
            "token_type": "bearer"
        }
    )


@router.get("/users", response_model=list[UserResponse])
def get_all_users(
    db: db_dependency
):
    users = db.query(User).all()
    return users


@router.get("/me", response_model=UserResponse)
def get_current_user_info(
    current_user: User = Depends(get_current_user)
):
    return current_user

@router.put("/me", response_model=UserResponse)
def update_current_user_info(
    user_update: UserUpdate,
    db: db_dependency,
    current_user: User = Depends(get_current_user)
):
    update_data = user_update.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(current_user, field, value)

    db.commit()
    db.refresh(current_user)

    return current_user


@router.post("/change-password")
def change_password(
    password_data:ChangePassword,
    db: db_dependency,
    current_user: User = Depends(get_current_user)
):
    if not verify_password(
        password_data.old_password,
        current_user.hashed_password
    ):
        raise HTTPException(
            status_code=400,
            detail="Old password is incorrect"
        )

    current_user.hashed_password = hash_password(
        password_data.new_password
    )
    db.commit()

    return JSONResponse(
        status_code=200,
        content={
            "message": "Password changed successfully"
        }
    )