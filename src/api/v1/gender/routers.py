from fastapi import APIRouter

from src.api.v1.gender.get_all import router as get_all
from src.api.v1.gender.get_detail import router as get_detail
from src.urls import v1_prefix_gender

router = APIRouter(
    prefix=v1_prefix_gender,
    tags=["V1 Gender"],
)

routes = [
    get_all,
    get_detail,
]

for i in routes:
    router.include_router(i)
