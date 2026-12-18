
from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from app.database import get_db

from app.models import User

from app.schemas.auth import UserResponse

from app.api.dependencies import (
    get_current_user,
    require_admin
)

from app.crud.users import get_all_users


router = APIRouter(
    prefix="/api/users",
    tags=["Users"]
)


# ---------------------------------
# CURRENT USER PROFILE
# ---------------------------------

@router.get(
    "/me",
    response_model=UserResponse
)
def get_my_profile(
    current_user: User = Depends(get_current_user)
):

    return current_user


# ---------------------------------
# ADMIN: GET ALL USERS
# ---------------------------------

@router.get(
    "/",
    response_model=list[UserResponse]
)
def list_users(
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):

    return get_all_users(db)
