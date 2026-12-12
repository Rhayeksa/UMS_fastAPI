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
    role_id: int = Body(...),
    username: str = Body(min_length=3),
    password: str = Body(min_length=8),
    name: str = Body(...),
    gender_id: int = Body(default=None),
    age: int = Body(default=None, ge=1, le=250),
):
    return await user_add(
        role_id=role_id,
        username=username,
        password=password,
        name=name,
        gender_id=gender_id,
        age=age,
    )
