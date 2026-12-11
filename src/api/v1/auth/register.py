from typing import Literal, Optional

from fastapi import APIRouter, Body
from fastapi_timeout import timeout

from src.logic.v1.user.add import f as user_add
from src.urls import api_register

router = APIRouter()


@router.post(
    path=api_register,
    name="register",
    description="Registeration new user",
)
@timeout(1.5)
async def f(
    role: Literal["admin", "user"] = Body(default="user"),
    username: str = Body(min_length=3),
    password: str = Body(min_length=8),
    name: str = Body(...),
    gender: Literal["Pria", "Wanita"] | None = Body(default=None),
    age: int | None = Body(default=None, ge=1, le=250),
    # age: Optional[int] = Body(default=None, ge=1, le=250),
    # gender: Optional[Literal["Pria", "Wanita"]] = Body(default=None),
    # role: Literal["administrator", "player"] = Body(default="player"),
):
    return await user_add(
        role_name=role,
        username=username,
        password=password,
        name=name,
        gender_name=gender,
        age=age,
    )
