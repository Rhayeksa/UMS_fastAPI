from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from src.config import NAV_ICON, NAV_TITLE, templates
from src.urls import v1_ctrl_user_edit
from src.util.v1.exception_handlers import http_code_500
from src.util.v1.navbar_menu import f as nav_menu
from src.util.v1.rate_limiter import limiter

router = APIRouter()


@router.get(
    path=v1_ctrl_user_edit + "/{user_id}",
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
        return templates.TemplateResponse(
            request=request,
            name="page/v1/user/add.html",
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
                    {"icon": "<i class='fa-solid fa-user-pen me-2'></i>", "text": "Edit"},
                    {"text": "username N"}
                ],
                # "data": data,
            },
        )
    except Exception as e:  # noqa: BLE001
        return await http_code_500(request, e)
