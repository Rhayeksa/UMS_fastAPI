import argparse
from datetime import datetime

from sqlalchemy import text

from src.config import POSTGRES_SCHEMA, logger, session


def f():
    parser = argparse.ArgumentParser(description="Script initial database")
    parser.add_argument("--force", action="store_true", help="Force initial database")
    args = parser.parse_args()
    created_at = updated_at = datetime.now()
    try:
        q = (
            session.execute(
                text(
                    """
                    SELECT schema_name
                    FROM information_schema.schemata
                    WHERE schema_name = :schema
                    """
                ),
                {"schema": POSTGRES_SCHEMA},
            )
            .mappings()
            .fetchone()
        )
        if q and not args.force:
            print(f"schema `{POSTGRES_SCHEMA}` already exists!")
            return
        if args.force:
            session.execute(text(f"DROP SCHEMA {POSTGRES_SCHEMA} CASCADE"))
        session.execute(text(f"CREATE SCHEMA {POSTGRES_SCHEMA}"))

        session.execute(
            text(
                f"""
                CREATE TABLE {POSTGRES_SCHEMA}.role(
                    role_id SERIAL PRIMARY KEY NOT NULL
                    , name VARCHAR(25) NOT NULL
                    , created_at TIMESTAMP NOT NULL
                    , updated_at TIMESTAMP NOT NULL
                    , deleted_at TIMESTAMP
                )
                """
            )
        )
        session.execute(
            text(
                f"""
                CREATE UNIQUE INDEX idx_role_active ON {POSTGRES_SCHEMA}.role (created_at, name)
                WHERE deleted_at IS NULL
                """
            )
        )
        role_input = ["admin", "user"]
        role = []
        for i in role_input:
            role.append(
                {
                    "name": i,
                    "created_at": created_at,
                    "updated_at": updated_at,
                },
            )
        session.execute(
            text(
                f"""
                INSERT INTO {POSTGRES_SCHEMA}.role(
                    "name"
                    , created_at
                    , updated_at
                )
                VALUES
                (
                    :name
                    , :created_at
                    , :updated_at
                )
                """
            ),
            role,
        )

        session.execute(
            text(
                f"""
                CREATE TABLE {POSTGRES_SCHEMA}.gender(
                    gender_id SERIAL PRIMARY KEY NOT NULL
                    , name VARCHAR(25) NOT NULL
                    , created_at TIMESTAMP NOT NULL
                    , updated_at TIMESTAMP NOT NULL
                    , deleted_at TIMESTAMP
                )
                """
            )
        )
        session.execute(
            text(
                f"""
                CREATE UNIQUE INDEX idx_gender_active ON {POSTGRES_SCHEMA}.gender (created_at, name)
                WHERE deleted_at IS NULL
                """
            )
        )
        gender_input = ["Pria", "Wanita"]
        gender = []
        for i in gender_input:
            gender.append(
                {
                    "name": i,
                    "created_at": created_at,
                    "updated_at": updated_at,
                },
            )
        session.execute(
            text(
                f"""
                INSERT INTO {POSTGRES_SCHEMA}.gender(
                    "name"
                    , created_at
                    , updated_at
                )
                VALUES
                (
                    :name
                    , :created_at
                    , :updated_at
                )
                """
            ),
            gender,
        )

        session.execute(
            text(
                f"""
                CREATE TABLE {POSTGRES_SCHEMA}.user(
                    user_id VARCHAR(45) PRIMARY KEY NOT NULL
                    , username VARCHAR(25) NOT NULL
                    , password TEXT NOT NULL
                    , name VARCHAR(45) NOT NULL
                    , age SMALLINT
                    , role_id INT NOT NULL REFERENCES {POSTGRES_SCHEMA}.role(role_id)
                    , gender_id INT REFERENCES {POSTGRES_SCHEMA}.gender(gender_id)
                    , created_at TIMESTAMP NOT NULL
                    , updated_at TIMESTAMP NOT NULL
                    , deleted_at TIMESTAMP
                )
                """
            )
        )
        session.execute(
            text(
                f"""
                CREATE INDEX idx_user_active ON {POSTGRES_SCHEMA}.user (created_at DESC, user_id DESC)
                WHERE deleted_at IS NULL
                """
            )
        )
        session.execute(
            text(
                f"""
                CREATE UNIQUE INDEX uq_user_username_active ON {POSTGRES_SCHEMA}.user (username)
                WHERE deleted_at IS NULL
                """
            )
        )
        session.execute(
            text(
                f"""
                CREATE INDEX idx_user_active_age ON {POSTGRES_SCHEMA}.user (age)
                WHERE deleted_at IS NULL
                """
            )
        )
        # Index untuk pencarian name (pilih salah satu sesuai kebutuhan)
        # Pencarian substring / case-insensitive (ILIKE '%...%') -> butuh ekstensi pg_trgm
        # session.execute(
        #     text(
        #         f"""
        #         CREATE INDEX idx_user_active_name_trgm ON {POSTGRES_SCHEMA}.user USING gin (LOWER(name) gin_trgm_ops)
        #         WHERE deleted_at IS NULL
        #         """
        #     )
        # )

        # image_type: [base64 | imgbb | minio]
        session.execute(
            text(
                f"""
                CREATE TABLE {POSTGRES_SCHEMA}.image(
                    image_id SERIAL PRIMARY KEY NOT NULL
                    , image TEXT NOT NULL
                    , image_type VARCHAR(15) NOT NULL
                    , user_id VARCHAR(45) NOT NULL REFERENCES {POSTGRES_SCHEMA}.user(user_id)
                    , created_at TIMESTAMP NOT NULL
                    , updated_at TIMESTAMP NOT NULL
                    , deleted_at TIMESTAMP
                )
                """
            )
        )
        session.execute(
            text(
                f"""
                CREATE UNIQUE INDEX idx_image_active ON {POSTGRES_SCHEMA}.image (created_at, image_type)
                WHERE deleted_at IS NULL
                """
            )
        )

        session.execute(
            text(
                f"""
                CREATE TABLE {POSTGRES_SCHEMA}.log(
                    log_id SERIAL PRIMARY KEY NOT NULL
                    , log_timestamp TIMESTAMP NOT NULL
                    , url TEXT NOT NULL
                    , req_method VARCHAR(15) NOT NULL
                    , action TEXT NOT NULL
                    , ip_address VARCHAR(15) NOT NULL
                    , user_id VARCHAR(45) NOT NULL REFERENCES {POSTGRES_SCHEMA}.user(user_id)
                    , created_at TIMESTAMP NOT NULL
                    , updated_at TIMESTAMP NOT NULL
                    , deleted_at TIMESTAMP
                )
                """
            )
        )
        session.execute(
            text(
                f"""
                CREATE UNIQUE INDEX idx_log_active ON {POSTGRES_SCHEMA}.log (created_at, log_timestamp, user_id)
                WHERE deleted_at IS NULL
                """
            )
        )

        print(f"schema `{POSTGRES_SCHEMA}` created")
        session.commit()
    except Exception:  # noqa: BLE001
        logger.exception("\nError 500 | Internal Server Error")


f()
