from sqlalchemy import text

from src.config import POSTGRES_SCHEMA, logger, session
from src.util.v1.response import f as response
from src.util.v1.verify_token import f as verify_token


async def f(
    x_access_token: str | None = None,
    exc_log: bool | None = True,
    role_id: int | None = None,
):
    if x_access_token != None:
        payload = verify_token(token=x_access_token)
        if payload == "INVALID_TOKEN":
            return response(
                code=401,
                message="Your session is invalid. Please log in again.",
            )
        elif payload == "TOKEN_EXPIRED":
            return response(
                code=401,
                message="Your session has expired. Please log in again.",
            )
    try:
        data = (
            session.execute(
                text(
                    f"""
                    SELECT
                        name
                        , created_at
                        , updated_at
                    FROM {POSTGRES_SCHEMA}.role
                    WHERE role_id = :role_id
                    """
                ),
                {"role_id": role_id},
            )
            .mappings()
            .fetchone()
        )
        session.commit()
        if not data:
            return response(code=404)
        return response(
            code=200,
            data=data,
        )
    except Exception:  # noqa: BLE001
        session.rollback()
        if exc_log:
            logger.exception("\nError 500 | Internal Server Error")
        return response(code=500)
