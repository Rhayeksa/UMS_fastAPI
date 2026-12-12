from fastapi import APIRouter

from src.api.v1.user.add import router as add
from src.api.v1.user.delete_by_id import router as delete_by_id
from src.api.v1.user.edit_by_id import router as edit_by_id
from src.api.v1.user.get_all import router as get_all
from src.api.v1.user.get_detail import router as get_detail
from src.urls import v1_prefix_user

router = APIRouter(
    prefix=v1_prefix_user,
    tags=["V1 User"],
)

routes = [
    add,
    get_all,
    get_detail,
    edit_by_id,
    delete_by_id,
]

for i in routes:
    router.include_router(i)
