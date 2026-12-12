from fastapi import APIRouter, Header, Query
from fastapi_timeout import timeout

from src.logic.v1.role.get_all import f as role_get_all
from src.urls import root

router = APIRouter()


@router.get(
    path=root,
    name="get all",
    description="Get all role",
)
@timeout(1.5)
async def f(
    pageNum: int = Query(default=None),
    pageSize: int = Query(default=None),
    name: str = Query(default=None),
    x_access_token: str = Header(convert_underscores=True),
):
    return await role_get_all(
        page_num=pageNum,
        page_size=pageSize,
        name=name,
        x_access_token=x_access_token,
    )
