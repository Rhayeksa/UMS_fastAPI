import json

from fastapi import APIRouter, Body, Request
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse, Response

from src.config import templates
from src.logic.v1.auth.login_submit import f as login
from src.logic.v1.user.get_all import f as user_get_all
from src.urls import v1_login, v1_register
from src.util.v1.exception_handlers import http_code_500
from src.util.v1.rate_limiter import limiter
from src.util.v1.response import f as response
from src.util.v1.verify_token import f as verify_token

router = APIRouter()


@router.get(
    path=v1_login,
    response_class=HTMLResponse,
    include_in_schema=False,
)
@limiter.limit("30/minute")  # limit di level API | second, minute, hour, day
async def f(request: Request):
    token = request.cookies.get("x-access-token")
    payload = verify_token(token=token)

    # if token and not isinstance(payload, str):
    #     return RedirectResponse(url="/")
    try:
        res = await user_get_all(page_size=1, page_num=1, role_id=1)
        res = json.loads(res.body)
        if res["status_code"] == 500:
            raise Exception  # noqa: TRY002
        if not res.get("data"):
            return RedirectResponse(url=v1_register)
        return templates.TemplateResponse(
            request=request,
            name="page/v1/auth/login.html",
            context={},
        )
    except Exception as e:  # noqa: BLE001
        return await http_code_500(request, e)
