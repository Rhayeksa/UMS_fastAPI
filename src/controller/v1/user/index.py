import uuid

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from src.config import NAV_ICON, NAV_TITLE, templates
from src.urls import v1_ctrl_user, v1_ctrl_user_add
from src.util.v1.exception_handlers import http_code_500
from src.util.v1.navbar_menu import f as nav_menu
from src.util.v1.rate_limiter import limiter

router = APIRouter()

@router.get(
    path=v1_ctrl_user,
    response_class=HTMLResponse,
    include_in_schema=False,
)
@limiter.limit("30/minute")  # limit di level API | second, minute, hour, day
async def f(request: Request):
    # token = request.cookies.get("x-access-token")
    # payload = verify_token(token=token)

    # if not token or isinstance(payload, str):
    #     return RedirectResponse(url="/login")
    try:
        data = []
        for i in range(20):
            id = uuid.uuid7()
            data.append(
                {
                    "username": f"Username {i + 1}",
                    "user_id": id,
                    "age": 18 + i,
                    "gender": "Pria",
                    "role": "Administrator",
                }
            )
        return templates.TemplateResponse(
            request=request,
            name="page/v1/user/index.html",
            context={
                "navbar": {
                    "title": NAV_TITLE,
                    "icon": NAV_ICON,
                    "menus": await nav_menu(token="token"),
                },
                "auth": {
                    "username": "Administrator",
                    "is_admin": True,
                },
                "breadcrumb": [
                    {"icon": "<i class='fa-solid fa-users me-2'></i>", "text": "User"},
                    {"icon": "<i class='fa-solid fa-users me-2'></i>", "text": "Users"},
                ],
                "link": {
                    "add": v1_ctrl_user_add,
                },
                "data": data,
                # "data": [],
            },
        )
    except Exception as e:  # noqa: BLE001
        return await http_code_500(request, e)
