from fastapi import APIRouter
from app.crud.accounts import create_user

accounts_router = APIRouter()

accounts_router.add_api_route(
    "/create",
    create_user,
    methods=['POST'],
    tags=["Accounts"],      
    name="create_new_user",  
    summary="Create User",   
    description="Register a new user and hash their password"
)