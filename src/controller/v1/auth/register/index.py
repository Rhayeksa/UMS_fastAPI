import json

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse

from src.config import templates
from src.logic.v1.user.get_all import f as user_get_all
from src.urls import v1_register
from src.util.v1.exception_handlers import http_code_500
from src.util.v1.rate_limiter import limiter
from src.util.v1.timeout import timeout
from src.util.v1.verify_token import f as verify_token

router = APIRouter()


@router.get(
    path=v1_register,
    response_class=HTMLResponse,
    include_in_schema=False,
)
@limiter.limit("30/minute")  # limit di level API | second, minute, hour, day
@timeout(2.0)
async def f(request: Request):
    # import asyncio
    # await asyncio.sleep(6)  # Simulasi proses berat selama 7 detik
    token = request.cookies.get("x-access-token")
    payload = verify_token(token=token)

    if token and not isinstance(payload, str):
        return RedirectResponse(url="/")

    try:
        res = await user_get_all(page_size=1, page_num=1, role_id=1)
        res = json.loads(res.body)
        if res["status_code"] == 500:
            raise Exception  # noqa: TRY002
        is_init_admin = not bool(res.get("data"))
        return templates.TemplateResponse(
            request=request,
            name="page/v1/auth/register.html",
            context={
                "is_init_admin": is_init_admin,
                "role": [],
                "gender": [],
            },
        )
    except Exception as e:  # noqa: BLE001
        return await http_code_500(request, e)
