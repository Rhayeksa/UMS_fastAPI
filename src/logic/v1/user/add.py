import json
import uuid

from sqlalchemy import text

from src.config import POSTGRES_SCHEMA, logger, session
from src.logic.v1.gender.get_detail import f as gender_get_detail
from src.logic.v1.role.get_detail import f as role_get_detail
from src.logic.v1.user.get_all import f as user_get_all
from src.util.v1.password import hash_password
from src.util.v1.response import f as response
from src.util.v1.timezone_now import f as timezone_now
from src.util.v1.verify_token import f as verify_token


async def f(
    role_id: str,
    username: str,
    password: str,
    name: str,
    gender_id: str | None = None,
    age: int | None = None,
    x_access_token: str | None = None,
):
    if age and not (age >= 1 and age <= 250):
        return response(code=400, message="Age must be between 1 and 250.")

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

    req = await user_get_all(username=username)
    user = json.loads(req.body)
    if user["status_code"] == 500:
        return req
    elif user["status_code"] == 200 and user.get("data"):
        return response(code=400, message="`username` already exists")

    if gender_id:
        req = await gender_get_detail(gender_id=gender_id)
        gender = json.loads(req.body)
        if gender["status_code"] == 500:
            return req
        elif gender["status_code"] == 404:
            return response(code=400, message="`gender id` not found")

    req = await role_get_detail(role_id=role_id)
    role = json.loads(req.body)
    if role["status_code"] == 500:
        return req
    elif role["status_code"] == 404:
        return response(code=400, message="`role id` not found")

    user_id = uuid.uuid4()
    now = timezone_now()
    try:
        # TODO: insert data
        session.execute(
            text(
                f"""
                INSERT INTO {POSTGRES_SCHEMA}.user(
                    user_id
                    , username
                    , "password"
                    , name
                    , age
                    , role_id
                    , gender_id
                    , created_at
                    , updated_at
                ) VALUES (
                    :user_id
                    , :username
                    , :password
                    , :name
                    , :age
                    , :role_id
                    , :gender_id
                    , :created_at
                    , :updated_at                
                )
                """
            ),
            {
                "user_id": user_id,
                "username": username,
                "password": hash_password(password),
                "name": name,
                "age": age,
                "role_id": role_id,
                "gender_id": gender_id,
                "created_at": now,
                "updated_at": now,
            },
        )
        # session.commit()
        return response(code=201)
    except Exception:  # noqa: BLE001
        session.rollback()
        logger.exception("\nError 500 | Internal Server Error")
        return response(code=500)
    finally:
        session.close()
