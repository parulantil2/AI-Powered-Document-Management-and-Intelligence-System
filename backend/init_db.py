
from sqlalchemy import select

from app.database import Base, engine, SessionLocal

# Import models so SQLAlchemy knows all table definitions
from app import models


def initialize_database():

    # Create all database tables
    Base.metadata.create_all(bind=engine)

    print("Database tables created successfully!")

    # Create a database session
    db = SessionLocal()

    try:

        # Default application roles
        default_roles = [
            {
                "name": "admin",
                "description": "Application administrator"
            },
            {
                "name": "employee",
                "description": "Regular application user"
            }
        ]

        # Insert roles only if they do not exist
        for role_data in default_roles:

            existing_role = db.scalar(
                select(models.Role).where(
                    models.Role.name == role_data["name"]
                )
            )

            if existing_role is None:

                new_role = models.Role(
                    name=role_data["name"],
                    description=role_data["description"]
                )

                db.add(new_role)

        # Save changes
        db.commit()

        print("Default roles inserted successfully!")

    except Exception:

        db.rollback()
        raise

    finally:

        db.close()


if __name__ == "__main__":
    initialize_database()
