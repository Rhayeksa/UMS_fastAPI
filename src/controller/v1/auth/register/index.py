import json

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse

from src.config import templates
from src.logic.v1.gender.get_all import f as gender_get_all
from src.logic.v1.role.get_all import f as role_get_all
from src.logic.v1.user.get_all import f as user_get_all
from src.urls import api_register, v1_prefix_auth, v1_ctrl_register
from src.util.v1.exception_handlers import http_code_500
from src.util.v1.rate_limiter import limiter
from src.util.v1.timeout import timeout
from src.util.v1.verify_token import f as verify_token

router = APIRouter()


@router.get(
    path=v1_ctrl_register,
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
        req = await user_get_all(page_size=1, page_num=1, role_id=1)
        user = json.loads(req.body)
        if user["status_code"] == 500:
            raise Exception  # noqa: TRY002
        is_init_admin = not bool(user.get("data"))

        req = await gender_get_all()
        gender = json.loads(req.body)
        if gender["status_code"] == 500:
            raise Exception  # noqa: TRY002
        gender = [{"gender_id": i["gender_id"], "name": i["name"]} for i in gender["data"]]

        req = await role_get_all()
        role = json.loads(req.body)
        if role["status_code"] == 500:
            raise Exception  # noqa: TRY002
        role = [{"role_id": i["role_id"], "name": i["name"]} for i in role["data"]]

        return templates.TemplateResponse(
            request=request,
            name="page/v1/auth/register.html",
            context={
                "is_init_admin": is_init_admin,
                "role": role,
                "gender": gender,  # get all gender
                "hx_post": v1_prefix_auth + api_register,
            },
        )
    except Exception as e:  # noqa: BLE001
        return await http_code_500(request, e)
