
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db

from app.schemas.auth import (
    UserRegister,
    UserLogin,
    UserResponse,
    TokenResponse
)

from app.crud.users import (
    get_user_by_email,
    get_role_by_name,
    create_user
)

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)


router = APIRouter(
    prefix="/api/auth",
    tags=["Authentication"]
)


# ---------------------------------
# USER REGISTRATION
# ---------------------------------

@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register_user(
    user_data: UserRegister,
    db: Session = Depends(get_db)
):

    # Check whether email already exists
    existing_user = get_user_by_email(
        db,
        user_data.email
    )

    if existing_user:

        raise HTTPException(
            status_code=409,
            detail="Email is already registered"
        )

    # Get default employee role
    employee_role = get_role_by_name(
        db,
        "employee"
    )

    if employee_role is None:

        raise HTTPException(
            status_code=500,
            detail="Default employee role is missing"
        )

    # Hash password
    hashed_password = hash_password(
        user_data.password
    )

    try:

        # Create database user
        new_user = create_user(
            db=db,
            name=user_data.name,
            email=user_data.email,
            password_hash=hashed_password,
            role_id=employee_role.id
        )

    except IntegrityError:

        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Email is already registered"
        )

    return new_user


# ---------------------------------
# USER LOGIN
# ---------------------------------

@router.post(
    "/login",
    response_model=TokenResponse
)
def login_user(
    login_data: UserLogin,
    db: Session = Depends(get_db)
):

    # Find user by email
    user = get_user_by_email(
        db,
        login_data.email
    )

    # Check user and password
    if (
        user is None
        or not verify_password(
            login_data.password,
            user.password_hash
        )
    ):

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )

    # Check account status
    if not user.is_active:

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is inactive"
        )

    # Generate JWT
    access_token = create_access_token(
        user.id
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }
