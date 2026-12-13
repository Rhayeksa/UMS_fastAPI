import json

from sqlalchemy import text

from src.config import IMAGE_TYPE, POSTGRES_SCHEMA, logger, session
from src.logic.v1.gender.get_detail import f as gender_get_detail
from src.logic.v1.role.get_detail import f as role_get_detail
from src.util.v1.pagination import f as pagination
from src.util.v1.response import f as response
from src.util.v1.verify_token import f as verify_token


async def f(
    page_num: int | None = None,
    page_size: int | None = None,
    username: str | None = None,
    name: str | None = None,
    age_min: int | None = None,
    age_max: int | None = None,
    role_id: int | None = None,
    gender_id: int | None = None,
    x_access_token: str | None = None,
):
    page_size = 5 if page_size is None else page_size
    page_num = 1 if page_num is None else page_num
    if page_num < 1 or page_size < 1:
        return response(
            code=400,
            message="page_num and page_size must be greater than 0",
        )
    if age_min and age_min < 1:
        return response(
            code=400,
            message="age_min must be greater than 0",
        )
    if age_max and age_max < 1:
        return response(
            code=400,
            message="age_max must be greater than 0",
        )
    if age_min and age_max and age_min > age_max:
        return response(
            code=400,
            message="age_min must not be greater than age_max",
        )
    if role_id:
        req = await role_get_detail(role_id=role_id)
        role = json.loads(req.body)
        if role["status_code"] == 500:
            return req
        elif role["status_code"] == 404:
            return response(code=400, message="`role id` not found")
    if gender_id:
        req = await gender_get_detail(gender_id=gender_id)
        gender = json.loads(req.body)
        if gender["status_code"] == 500:
            return req
        elif gender["status_code"] == 404:
            return response(code=400, message="`gender id` not found")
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
                    # CTE-based Deferred Join
                    f"""
                    WITH user_pagination AS (
                        SELECT
                            u.user_id
                            , u.created_at
                        FROM {POSTGRES_SCHEMA}.user u
                        WHERE u.deleted_at IS NULL
                            AND (:username IS NULL OR u.username = :username)
                            AND (:name IS NULL OR u.name ILIKE '%' || :name || '%')
                            AND (:age_min IS NULL OR u.age >= :age_min)
                            AND (:age_max IS NULL OR u.age <= :age_max)
                            AND (:role_id IS NULL OR u.role_id = :role_id)
                            AND (:gender_id IS NULL OR u.gender_id = :gender_id)
                        ORDER BY u.created_at DESC, u.user_id DESC
                        LIMIT :limit
                        OFFSET :offset
                    )
                    SELECT
                        u.user_id
                        , u.created_at
                        , u.updated_at
                        , u.username
                        , u.name
                        , u.age
                        , r.name AS role_name
                        , g.name AS gender_name
                        , i.image
                    FROM user_pagination up
                    INNER JOIN {POSTGRES_SCHEMA}.user u ON u.user_id = up.user_id
                    LEFT JOIN {POSTGRES_SCHEMA}.role r ON r.role_id = u.role_id
                    LEFT JOIN {POSTGRES_SCHEMA}.gender g ON g.gender_id = u.gender_id
                    LEFT JOIN {POSTGRES_SCHEMA}.image i ON i.user_id = u.user_id
                        AND i.deleted_at IS NULL
                        AND i.image_type = :image_type
                    ORDER BY u.created_at DESC, u.user_id DESC
                    """
                ),
                {
                    "username": username if username else None,
                    "name": name if name else None,
                    "role_id": role_id if role_id else None,
                    "gender_id": gender_id if gender_id else None,
                    "age_min": age_min if age_min else None,
                    "age_max": age_max if age_max else None,
                    "limit": page_size,
                    "offset": (page_num - 1) * page_size,
                    "image_type": IMAGE_TYPE,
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
