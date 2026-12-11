from typing import Literal

from fastapi import APIRouter, Body
from fastapi_timeout import timeout

from src.logic.v1.auth.login import f as auth_login
from src.urls import api_login

router = APIRouter()


@router.post(
    path=api_login,
    name="login",
    description="Login user",
)
@timeout(1.5)
async def f(
    username: str = Body(...),
    password: str = Body(...),
):
    return await auth_login(
        username=username,
        password=password,
    )
