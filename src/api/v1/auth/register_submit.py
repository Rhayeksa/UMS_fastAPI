import json

from fastapi import APIRouter, Request
from sqlalchemy import text

from src.config import POSTGRES_SCHEMA, logger, session
from src.logic.v1.auth.register_submit import f as register_submit
from src.logic.v1.user.get_all import f as user_get_all
from src.urls import v1_api_register
from src.util.v1.rate_limiter import limiter
from src.util.v1.response import f as response
from src.util.v1.timeout import timeout

router = APIRouter()


@router.post(
    path=v1_api_register,
    # response_class=HTMLResponse,
    include_in_schema=False,
)
@limiter.limit("30/minute")  # limit di level API | second, minute, hour, day
@timeout(2.0)
async def f(
    role_id: int = Body(...),
    username: str = Body(...),
    password: str = Body(...),
    name: str,
    age: int,
    gender_id: int,
    exc_log: bool | None = True,
): return register_submit(

)
