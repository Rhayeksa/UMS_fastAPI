from fastapi import APIRouter, Header, Query
from fastapi_timeout import timeout

from src.urls import root

# from src.logic.v1.user.add import f as user_add

router = APIRouter()


@router.get(
    path=root,
    name="get all log",
    description="Get all log user",
)
@timeout(1.5)
async def f(
    pageNum: int = Query(default=None),
    pageSize: int = Query(default=None),
    username: int = Query(default=None, min_length=3),
    x_access_token: str = Header(convert_underscores=True),
):
    return {}
