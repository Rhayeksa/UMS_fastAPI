from datetime import datetime

from fastapi import APIRouter, Header, Query
from fastapi_timeout import timeout

from src.logic.v1.log.get_all import f as log_get_all
from src.urls import root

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
    fromDate: datetime = Query(  # noqa: B008
        default=None, description="Format ISO 8601, misal: 2026-12-01T00:00:00"
    ),
    toDate: datetime = Query(  # noqa: B008
        default=None, description="Format ISO 8601, misal: 2026-12-01T00:00:00"
    ),
    username: int = Query(default=None, min_length=3),
    x_access_token: str = Header(convert_underscores=True),
):
    return await log_get_all(
        page_num=pageNum,
        page_size=pageSize,
        from_date=fromDate,
        to_date=toDate,
        username=username,
        x_access_token=x_access_token,
    )
