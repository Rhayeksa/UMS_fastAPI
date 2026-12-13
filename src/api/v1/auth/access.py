from fastapi import APIRouter, Header, Path
from fastapi_timeout import timeout

# from src.logic.v1.user.get_detail import f as user_get_detail
from src.urls import api_access

router = APIRouter()


@router.get(
    path=api_access + "/{user_id}",
    name="get access",
    description="Get access user",
)
@timeout(1.5)
async def f(
    user_id: str = Path(...),
    x_access_token: str = Header(convert_underscores=True),
):
    return {
        "data_access": "data_access",
    }
