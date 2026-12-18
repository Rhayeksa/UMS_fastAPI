import json

from fastapi import APIRouter, Body, Request

from src.logic.v1.auth.login import f as login
from src.urls import v1_ctrl_login
from src.util.v1.rate_limiter import limiter
from src.util.v1.response import f as response

router = APIRouter()


@router.post(
    path=v1_ctrl_login,
    include_in_schema=False,
)
@limiter.limit("5/minute")  # limit di level API | second, minute, hour, day
async def f(
    request: Request,
    username: str = Body(...),
    password: str = Body(...),
):
    token = await login(username=username, password=password)

    if token.status_code != 200:
        code = token.status_code
        token = json.loads(token.body)
        msg = token["message"]
        return response(code=code, message=msg)

    token = json.loads(token.body)
    res = response(code=200)
    res.headers["HX-Redirect"] = "/"
    res.set_cookie("x-access-token", token["data"]["x-access-token"])
    return res
