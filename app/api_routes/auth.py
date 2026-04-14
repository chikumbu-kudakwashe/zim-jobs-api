from fastapi import APIRouter
from app.crud.auth import login, refresh

auth_router = APIRouter()

auth_router.add_api_route(
    "auth/login",
    login,
    methods=['POST'],
    tags=['Auth'],
    name="login a user",
    description="Login a user using email and password and return access and refresh token "
)