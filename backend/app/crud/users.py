
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models import User, Role


# Find user by email
def get_user_by_email(
    db: Session,
    email: str
):

    statement = select(User).where(
        User.email == email
    )

    return db.scalar(statement)


# Find user by ID
def get_user_by_id(
    db: Session,
    user_id: int
):

    statement = select(User).where(
        User.id == user_id
    )

    return db.scalar(statement)


# Find role by name
def get_role_by_name(
    db: Session,
    role_name: str
):

    statement = select(Role).where(
        Role.name == role_name
    )

    return db.scalar(statement)


# Create user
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


# Get all users
def get_all_users(db: Session):

    statement = select(User).order_by(User.id)

    return list(db.scalars(statement).all())


# Update user name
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
