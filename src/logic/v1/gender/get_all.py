from sqlalchemy import text

from src.config import POSTGRES_SCHEMA, logger, session
from src.util.v1.pagination import f as pagination
from src.util.v1.response import f as response
from src.util.v1.verify_token import f as verify_token


async def f(
    page_num: int | None = None,
    page_size: int | None = None,
    name: str | None = None,
    x_access_token: str | None = None,
):
    page_size = 5 if page_size is None else page_size
    page_num = 1 if page_num is None else page_num
    if page_num < 1 or page_size < 1:
        return response(
            code=400,
            message="page_num and page_size must be greater than 0",
        )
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
                        gender_id
                        , name
                        , created_at
                        , updated_at
                    FROM {POSTGRES_SCHEMA}.gender
                    WHERE deleted_at IS NULL
                    AND (:name IS NULL OR name ILIKE '%' || :name || '%')
                    LIMIT :limit
                    OFFSET :offset
                    """
                ),
                {
                    "name": name,
                    "limit": page_size,
                    "offset": (page_num - 1) * page_size,
                },
            )
            .mappings()
            .fetchall()
        )
        session.commit()
        return response(
            code=200,
            data=data,
            page=pagination(page_size=page_size, current_page=page_num),
        )
    except Exception:  # noqa: BLE001
        session.rollback()
        logger.exception("\nError 500 | Internal Server Error")
        return response(code=500)
    finally:
        session.close()
