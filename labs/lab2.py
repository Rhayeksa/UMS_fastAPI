
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from sqlalchemy.exc import SQLAlchemyError

# === CONFIG ===
DB_HOST = "localhost"
DB_PORT = 5432
DB_USER = "postgres"
DB_PASSWORD = "password"
DB_NAME = "ums_db"

# === CONNECTION ===
url = URL.create(
    drivername="postgresql+psycopg",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database="postgres",
)

engine = create_engine(
    url,
    isolation_level="AUTOCOMMIT",
)

# === CREATE DATABASE ===
try:
    with engine.connect() as connection:
        exists = connection.execute(
            text(
                "SELECT 1 FROM pg_database WHERE datname = :name"
            ),
            {"name": DB_NAME},
        ).scalar()

        if exists:
            print(f"Database '{DB_NAME}' already exists.")
        else:
            database_name = (
                engine.dialect.identifier_preparer.quote(DB_NAME)
            )

            connection.exec_driver_sql(
                f"CREATE DATABASE {database_name}"
            )

            print(f"Database '{DB_NAME}' created successfully.")

except SQLAlchemyError as e:
    print(f"Database creation failed: {e}")

finally:
    engine.dispose()
