from fastapi import APIRouter, Header, Path
from fastapi_timeout import timeout

from src.logic.v1.user.add import f as user_add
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
    return {}
