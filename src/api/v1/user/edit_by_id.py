from fastapi import APIRouter, Body, Header, Path
from fastapi_timeout import timeout

from src.logic.v1.user.edit_by_id import f as user_edit_by_id
from src.urls import root

router = APIRouter()


@router.put(
    path=root + "{user_id}",
    name="edit by id",
    description="edit user by id",
)
@timeout(1.5)
async def f(
    user_id: str = Path(...),
    username: str = Body(default=None, min_length=3),
    password: str = Body(default=None, min_length=8),
    name: str = Body(default=None),
    role_id: int = Body(default=None),
    gender_id: int = Body(default=None),
    age: int = Body(default=None, ge=1, le=250),
    x_access_token: str = Header(convert_underscores=True),
):
    return await user_edit_by_id(
        user_id=user_id,
        username=username,
        password=password,
        name=name,
        role_id=role_id,
        gender_id=gender_id,
        age=age,
        x_access_token=x_access_token,
    )
