from fastapi import APIRouter, Header, Path
from fastapi_timeout import timeout

from src.logic.v1.role.get_detail import f as role_get_detail
from src.urls import root

router = APIRouter()


@router.get(
    path=root + "{role_id}",
    name="get detail",
    description="Get detail role",
)
@timeout(1.5)
async def f(
    role_id: str = Path(...),
    x_access_token: str = Header(convert_underscores=True),
):
    return await role_get_detail(
        role_id=role_id,
        x_access_token=x_access_token,
    )
