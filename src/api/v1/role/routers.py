from fastapi import APIRouter

from src.api.v1.role.get_all import router as get_all
from src.api.v1.role.get_detail import router as get_detail
from src.urls import v1_prefix_role

router = APIRouter(
    prefix=v1_prefix_role,
    tags=["V1 Role"],
)

routes = [
    get_all,
    get_detail,
]

for i in routes:
    router.include_router(i)
