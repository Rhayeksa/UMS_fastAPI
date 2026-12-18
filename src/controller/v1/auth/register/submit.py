import json

from fastapi import APIRouter, Request
from sqlalchemy import text

from src.config import POSTGRES_SCHEMA, logger, session
from src.logic.v1.user.get_all import f as user_get_all
from src.urls import v1_ctrl_register
from src.util.v1.rate_limiter import limiter
from src.util.v1.response import f as response
from src.util.v1.timeout import timeout

router = APIRouter()


@router.post(
    path=v1_ctrl_register,
    response_class=HTMLResponse,
    include_in_schema=False,
)
@limiter.limit("30/minute")  # limit di level API | second, minute, hour, day
@timeout(2.0)
async def f(
    role_id: int,
    username: str,
    password: str,
    name: str,
    age: int,
    gender_id: int,
    exc_log: bool | None = True,
):
    try:
        res = await user_get_all(
            exc_log=False,
            page_size=1,
            page_num=1,
            username=username,
        )
        res = json.loads(res.body)
        if res["status_code"] == 500:
            raise Exception  # noqa: TRY002
        elif res["status_code"] == 200 and res.get("data"):
            return response(code=400, message="`username` already exists")
        # role = session.execute(
        #     text(
        #         f"""
        #         SELECT 1 FROM
        #         """
        #     )
        # )
        return response(code=201)
    except Exception:  # noqa: BLE001
        session.rollback()
        logger.exception("\nError 500 | Internal Server Error")
        return response(code=500)
