from fastapi import APIRouter, status

from app.schemas.user_schema import UserRegister
from app.services.auth_service import register_user_service

router = APIRouter()


@router.post(
    "/register",
    status_code=status.HTTP_201_CREATED
)
def register_user(user: UserRegister):

    return register_user_service(user)