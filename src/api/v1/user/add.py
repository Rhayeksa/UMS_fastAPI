from typing import Literal

from fastapi import APIRouter, Body, Header
from fastapi_timeout import timeout

from src.logic.v1.user.add import f as user_add
from src.urls import root

router = APIRouter()


@router.post(
    path=root,
    name="add",
    description="Add new user",
)
@timeout(1.5)
async def f(
    role: Literal["admin", "user"] = Body(default="user"),
    username: str = Body(min_length=3),
    password: str = Body(min_length=8),
    name: str = Body(...),
    gender: Literal["Pria", "Wanita"] | None = Body(default=None),
    age: int | None = Body(default=None, ge=1, le=250),
    x_access_token: str = Header(convert_underscores=True),
):
    return await user_add(
        role_name=role,
        username=username,
        password=password,
        name=name,
        gender_name=gender,
        age=age,
        x_access_token=x_access_token,
    )
