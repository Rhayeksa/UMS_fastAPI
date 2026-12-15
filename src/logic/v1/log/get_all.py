# TODO: buat ager implementasi hak akses
from datetime import datetime

from sqlalchemy import text

from src.config import POSTGRES_SCHEMA, logger, session
from src.util.v1.pagination import f as pagination
from src.util.v1.response import f as response
from src.util.v1.verify_token import f as verify_token


async def f(
    page_num: int | None = None,
    page_size: int | None = None,
    from_date: datetime | None = None,
    to_date: datetime | None = None,
    username: str | None = None,
    is_paging: bool = True,
    x_access_token: str | None = None,
):
    if is_paging:
        page_size = 5 if page_size is None else page_size
        page_num = 1 if page_num is None else page_num
        if page_num < 1 or page_size < 1:
            return response(
                code=400,
                message="page_num and page_size must be greater than 0",
            )
    if from_date and to_date and from_date > to_date:
        return response(
            code=400,
            message="from_date must not be greater than to_date",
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
                        l.log_id
                        , l.created_at AS "timestamp"
                        , u.username
                        , l.ip_address
                        , l.url
                        , l.req_method
                        , l.action AS "action"
                    FROM {POSTGRES_SCHEMA}.log l
                    INNER JOIN {POSTGRES_SCHEMA}.user u ON u.user_id = l.user_id
                    WHERE l.deleted_at IS NULL
                        AND (:from_date IS NULL OR l.created_at >= :from_date)
                        AND (:to_date IS NULL OR l.created_at <= :to_date)
                        AND (:username IS NULL OR u.username = :username)
                    ORDER BY l.created_at DESC, l.log_id DESC
                    LIMIT :limit
                    OFFSET :offset
                    """
                ),
                {
                    "username": username if username else None,
                    "from_date": from_date if from_date else None,
                    "to_date": to_date if to_date else None,
                    "limit": page_size if is_paging else None,
                    "offset": (page_num - 1) * page_size if is_paging else None,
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
