from fastapi import APIRouter, Header, Path
from fastapi_timeout import timeout

from src.logic.v1.gender.get_detail import f as gender_get_detail
from src.urls import root

router = APIRouter()


@router.get(
    path=root + "{gender_id}",
    name="get detail",
    description="Get detail gender",
)
@timeout(1.5)
async def f(
    gender_id: str = Path(...),
    x_access_token: str = Header(convert_underscores=True),
):
    return await gender_get_detail(
        gender_id=gender_id,
        x_access_token=x_access_token,
    )
