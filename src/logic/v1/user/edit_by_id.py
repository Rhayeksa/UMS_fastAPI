import json

from sqlalchemy import text

from src.config import POSTGRES_SCHEMA, logger, session
from src.logic.v1.gender.get_detail import f as gender_get_detail
from src.logic.v1.role.get_detail import f as role_get_detail
from src.logic.v1.user.get_all import f as user_get_all
from src.logic.v1.user.get_detail import f as user_get_detail
from src.util.v1.password import hash_password
from src.util.v1.response import f as response
from src.util.v1.timezone_now import f as timezone_now
from src.util.v1.verify_token import f as verify_token


async def f(
    user_id: str,
    username: str | None = None,
    password: str | None = None,
    name: str | None = None,
    role_id: str | None = None,
    gender_id: str | None = None,
    age: int | None = None,
    x_access_token: str | None = None,
):
    if age and not (age >= 1 and age <= 250):
        return response(code=400, message="Age must be between 1 and 250.")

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
    user = user.get("data")

    if username and username != user["username"]:
        req = await user_get_all(username=username)
        user1 = json.loads(req.body)
        if user1["status_code"] == 500:
            return req
        elif user1["status_code"] == 200 and user1.get("data"):
            return response(code=400, message="`username` already exists")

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

    now = timezone_now()
    try:
        session.execute(
            text(
                f"""
                UPDATE {POSTGRES_SCHEMA}.user
                SET updated_at = :updated_at
                    , username = :username
                    , password = :password
                    , name = :name
                    , role_id = :role_id
                    , gender_id = :gender_id
                    , age = :age
                WHERE deleted_at IS NULL
                    AND user_id = :user_id
                """
            ),
            {
                "user_id": user_id,
                "updated_at": now,
                "username": username if username else user["username"],
                "password": hash_password(password) if password else user["password"],
                "name": name if name else user["name"],
                "role_id": role_id if role_id else user["role_id"],
                "gender_id": gender_id if gender_id else user["gender_id"],
                "age": age if age else user["age"],
            },
        )
        session.commit()
        return response(code=200, message="User updated successfully.")
    except Exception:  # noqa: BLE001
        session.rollback()
        logger.exception("\nError 500 | Internal Server Error")
        return response(code=500)
    finally:
        session.close()
