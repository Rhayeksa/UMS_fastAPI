from fastapi import APIRouter, Header, Path
from fastapi_timeout import timeout

from src.logic.v1.user.delete_by_id import f as user_delete_by_id
from src.urls import root

router = APIRouter()


@router.delete(
    path=root + "{user_id}",
    name="delete by id",
    description="delete user by id",
)
@timeout(1.5)
async def f(
    user_id: str = Path(...),
    x_access_token: str = Header(convert_underscores=True),
):
    return await user_delete_by_id(
        user_id=user_id,
        x_access_token=x_access_token,
    )
