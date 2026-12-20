from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session


from database.connection import get_db
from database.models import User
from schema.user_schema import UserCreate, UserResponse
from core.security import hash_password


router = APIRouter(prefix="/auth",tags=["Authentication"])


@router.post("/signup",response_model=UserResponse,
             status_code=status.HTTP_201_CREATED)
def signup(
    user_data:UserCreate,
    db:Session = Depends(get_db)                
        ):
    existing_email = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail ="Email already exists"
        )

    existing_username = db.query(User).filter(
            User.username == user_data.username
        ).first()
    if existing_username:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail = "Username already exists"
        )

    hashed_password = hash_password(user_data.password)

    new_user = User(
        username=user_data.username,
        email=user_data.email,
        hashed_password=hashed_password
    )

    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
    except Exception:
        db.rollback()
        raise
    return new_user
