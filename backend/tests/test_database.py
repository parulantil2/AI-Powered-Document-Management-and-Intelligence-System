from sqlalchemy import text, inspect

from app.database import engine


def test_database_connection():

    with engine.connect() as connection:

        result = connection.execute(text("SELECT 1"))

        assert result.scalar_one() == 1


def test_required_tables_exist():

    inspector = inspect(engine)

    tables = inspector.get_table_names()

    expected_tables = {
        "roles",
        "users",
        "documents",
        "document_pages",
        "document_chunks",
        "conversations",
        "chat_messages",
        "document_permissions",
        "activity_logs"
    }

    assert expected_tables.issubset(set(tables))


def test_database_roles_exist():

    with engine.connect() as connection:

        result = connection.execute(
            text("SELECT COUNT(*) FROM roles")
        )

        assert result.scalar_one() >= 2