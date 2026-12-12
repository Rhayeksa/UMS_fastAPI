import json
import uuid

from sqlalchemy import text

from src.config import POSTGRES_SCHEMA, logger, session
from src.logic.v1.gender.get_all import f as gender_get_all
from src.logic.v1.role.get_all import f as role_get_all
from src.logic.v1.user.get_all import f as user_get_all
from src.util.v1.password import hash_password
from src.util.v1.response import f as response
from src.util.v1.timezone_now import f as timezone_now
from src.util.v1.verify_token import f as verify_token


async def f(
    role_name: str,
    username: str,
    password: str,
    name: str,
    gender_name: str | None = None,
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

    req = await gender_get_all(
        name=gender_name,
        page_size=1,
    )
    gender = json.loads(req.body)
    if gender["status_code"] == 500:
        return req
    elif gender["status_code"] == 200 and not gender.get("data"):
        return response(code=400, message="`gender` not found")

    req = await role_get_all(
        name=role_name,
        page_size=1,
    )
    role = json.loads(req.body)
    if role["status_code"] == 500:
        return req
    elif role["status_code"] == 200 and not role.get("data"):
        return response(code=400, message="`role` not found")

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
                "role_id": role.get("data")[0]["role_id"],
                "gender_id": gender.get("data")[0]["gender_id"],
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
