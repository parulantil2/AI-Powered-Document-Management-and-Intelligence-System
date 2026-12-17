
from app.database import SessionLocal
from sqlalchemy import select
from app.models import Role

from app.crud.users import (
    create_user,
    get_user_by_email,
    get_all_users,
    update_user_name,
    delete_user
)


db = SessionLocal()

employee_role = db.scalar(
    select(Role).where(Role.name == "employee")
)

if employee_role is None:
    raise RuntimeError("Employee role not found")

try:

    # CREATE
    user = create_user(
        db=db,
        name="Test User",
        email="testuser@example.com",
        password_hash="temporary-test-hash",
        role_id=employee_role.id
    )

    print("Created:", user.id, user.name)

    # READ
    found_user = get_user_by_email(
        db,
        "testuser@example.com"
    )

    print("Found:", found_user.email)

    # READ ALL
    users = get_all_users(db)

    print("Total users:", len(users))

    # UPDATE
    updated_user = update_user_name(
        db,
        user.id,
        "Updated Test User"
    )

    print("Updated:", updated_user.name)

    # DELETE
    deleted = delete_user(db, user.id)

    print("Deleted:", deleted)

finally:

    db.close()
