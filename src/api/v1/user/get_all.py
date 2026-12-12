from typing import Literal, Optional

from fastapi import APIRouter, Body, Form, Header, Query
from fastapi_timeout import timeout

from src.logic.v1.user.add import f as user_add
from src.urls import root

router = APIRouter()


@router.get(
    path=root,
    name="get all",
    description="Get all user",
)
@timeout(1.5)
async def f(
    pageNum: int = Query(default=None),
    pageSize: int = Query(default=None),
    role: Literal["admin", "user"] = Query(default=None),
    username: int = Query(default=None, min_length=3),
    name: str = Query(default=None),
    gender: Literal["Pria", "Wanita"] = Query(default=None),
    age: int = Query(default=None, ge=1, le=250),
    x_access_token: str = Header(convert_underscores=True),
):
    return {}
