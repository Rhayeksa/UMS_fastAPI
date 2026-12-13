import json

from sqlalchemy import text

from src.config import POSTGRES_SCHEMA, logger, session
from src.logic.v1.user.get_detail import f as user_get_detail
from src.util.v1.response import f as response
from src.util.v1.timezone_now import f as timezone_now
from src.util.v1.verify_token import f as verify_token


async def f(
    user_id: str,
    x_access_token: str | None = None,
):
    if x_access_token:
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

    req = await user_get_detail(user_id=user_id)
    user = json.loads(req.body)
    if user["status_code"] == 500:
        return req
    elif user["status_code"] == 404:
        return response(code=400, message="`user id` not found")

    now = timezone_now()
    try:
        # TODO delete user by id
        session.execute(
            text(
                f"""
                UPDATE {POSTGRES_SCHEMA}.user
                SET deleted_at = :deleted_at
                WHERE deleted_at IS NULL
                    AND user_id = :user_id
                """
            ),
            {
                "user_id": user_id,
                "deleted_at": now,
            },
        )

        session.commit()
        return response(code=200, message="User deleted successfully.")
    except Exception:  # noqa: BLE001
        session.rollback()
        logger.exception("\nError 500 | Internal Server Error")
        return response(code=500)
    finally:
        session.close()
