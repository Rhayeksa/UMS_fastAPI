from fastapi import APIRouter, Header, Path
from fastapi_timeout import timeout

from src.logic.v1.user.get_detail import f as user_get_detail
from src.urls import root

router = APIRouter()


@router.get(
    path=root + "{user_id}",
    name="get detail",
    description="Get detail user",
)
@timeout(1.5)
async def f(
    user_id: str = Path(...),
    x_access_token: str = Header(convert_underscores=True),
):
    return await user_get_detail(
        user_id=user_id,
        x_access_token=x_access_token,
    )
