from typing import Literal, Optional

from fastapi import APIRouter, Body

from src.urls import v1_user
from src.util.v1.rate_limiter import limiter

router = APIRouter()


@router.post(
    path=v1_user,
    name="add",
    description="Add new user",
)
@limiter.limit("3/minute")  # limit di level API | second, minute, hour, day
async def f(
    name: str = Body(...),
    username: str = Body(...),
    password: str = Body(...),
    age: Optional[int] = Body(default=None, ge=1, le=250),
    gender: Optional[Literal["M", "F"]] = Body(default=None),
    role: Literal["administrator", "player"] = Body(default="player"),
):
    pass
