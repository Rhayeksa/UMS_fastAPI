from fastapi import APIRouter
from fastapi.responses import RedirectResponse

from src.urls import v1_ctrl_logout

router = APIRouter()


@router.get(
    path=v1_ctrl_logout,
    include_in_schema=False,
)
async def f():
    res = RedirectResponse(url="/login")
    res.delete_cookie(key="x-access-token", path="/")
    return res
