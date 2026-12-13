from fastapi import APIRouter

from src.api.v1.auth.access import router as access
from src.api.v1.auth.login import router as login
from src.api.v1.auth.register import router as register
from src.urls import v1_prefix_auth

router = APIRouter(
    prefix=v1_prefix_auth,
    tags=["V1 Auth"],
)

routes = [
    register,
    login,
    access,
]

for i in routes:
    router.include_router(i)
