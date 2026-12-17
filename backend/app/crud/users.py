
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models import User


# CREATE USER
def create_user(
    db: Session,
    name: str,
    email: str,
    password_hash: str,
    role_id: int
):

    new_user = User(
        name=name,
        email=email,
        password_hash=password_hash,
        role_id=role_id
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return new_user


# READ USER BY ID
def get_user_by_id(
    db: Session,
    user_id: int
):

    statement = select(User).where(
        User.id == user_id
    )

    return db.scalar(statement)


# READ USER BY EMAIL
def get_user_by_email(
    db: Session,
    email: str
):

    statement = select(User).where(
        User.email == email
    )

    return db.scalar(statement)


# READ ALL USERS
def get_all_users(db: Session):

    statement = select(User).order_by(User.id)

    return list(db.scalars(statement).all())


# UPDATE USER
def update_user_name(
    db: Session,
    user_id: int,
    new_name: str
):

    user = get_user_by_id(db, user_id)

    if user is None:
        return None

    user.name = new_name

    db.commit()

    db.refresh(user)

    return user


# DELETE USER
def delete_user(
    db: Session,
    user_id: int
):

    user = get_user_by_id(db, user_id)

    if user is None:
        return False

    db.delete(user)

    db.commit()

    return True
