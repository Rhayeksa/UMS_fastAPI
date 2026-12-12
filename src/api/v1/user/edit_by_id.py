from typing import Literal

from fastapi import APIRouter, Body, Header, Path
from fastapi_timeout import timeout

# from src.logic.v1.user.add import f as user_add
from src.urls import root

router = APIRouter()


@router.put(
    path=root + "{user_id}",
    name="edit by id",
    description="edit user by id",
)
@timeout(1.5)
async def f(
    user_id: str = Path(...),
    role: Literal["admin", "user"] = Body(default=None),
    username: str = Body(default=None, min_length=3),
    password: str = Body(default=None, min_length=8),
    name: str = Body(...),
    gender: Literal["Pria", "Wanita"] | None = Body(default=None),
    age: int | None = Body(default=None, ge=1, le=250),
    x_access_token: str = Header(convert_underscores=True),
):
    return {}
