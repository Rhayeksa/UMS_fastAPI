from sqlalchemy import text

from src.config import POSTGRES_SCHEMA, logger, session
from src.util.v1.generate_token import f as generate_token
from src.util.v1.password import verify_password
from src.util.v1.response import f as response


async def f(
    username: str,
    password: str,
):
    try:
        data = (
            session.execute(
                text(
                    f"""
                    SELECT user_id, username, password
                    FROM {POSTGRES_SCHEMA}.user
                    WHERE deleted_at IS NULL
                    AND username = :username
                    """
                ),
                {"username": username},
            )
            .mappings()
            .fetchone()
        )
        if not data or not verify_password(plain=password, hashed=data["password"]):
            return response(code=400, message="Invalid username or password")

        session.commit()
        return response(
            code=200,
            data=generate_token(payload={"user_id": data["user_id"]}),
        )
    except Exception:  # noqa: BLE001
        session.rollback()
        logger.exception("\nError 500 | Internal Server Error")
        return response(code=500)
    finally:
        session.close()
