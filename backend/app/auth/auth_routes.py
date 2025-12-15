from fastapi import APIRouter, Response
from app.auth.auth_controller import register_user, login_user
from app.auth.auth_schemas import UserRegister, UserLogin

router = APIRouter(prefix="/auth")

@router.post("/register")
async def register(data: UserRegister):
    return await register_user(data)

@router.post("/login")
async def login(data: UserLogin, response: Response):
    token_data = await login_user(data)

    response.set_cookie(
        key="access_token",
        value=token_data["access_token"],
        httponly=True,
        samesite="lax",
        secure=False
    )

    return {"message": "Login successful"}
