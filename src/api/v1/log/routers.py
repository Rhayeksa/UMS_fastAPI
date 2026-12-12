from fastapi import APIRouter

from src.api.v1.log.get_all import router as get_all
from src.urls import v1_prefix_log

router = APIRouter(
    prefix=v1_prefix_log,
    tags=["V1 Log"],
)

routes = [
    get_all,
]

for i in routes:
    router.include_router(i)
