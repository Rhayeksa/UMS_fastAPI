from fastapi import APIRouter, Header, Query
from fastapi_timeout import timeout

from src.logic.v1.user.get_all import f as user_get_all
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
    username: str = Query(default=None, min_length=3),
    name: str = Query(default=None),
    role_id: int = Query(default=None),
    gender_id: int = Query(default=None),
    ageMin: int = Query(default=None, ge=1, le=250),
    ageMax: int = Query(default=None, ge=1, le=250),
    x_access_token: str = Header(convert_underscores=True),
):
    return await user_get_all(
        page_num=pageNum,
        page_size=pageSize,
        username=username,
        name=name,
        age_min=ageMin,
        age_max=ageMax,
        role_id=role_id,
        gender_id=gender_id,
        x_access_token=x_access_token,
    )
