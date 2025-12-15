from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.templating import Jinja2Templates
from app.utils.jwt_handler import get_current_user
from app.admin.admin_controller import get_all_users, get_all_entries

router = APIRouter(prefix="/admin")
templates = Jinja2Templates(directory="app/templates")

# Admin page
@router.get("/dashboard")
async def admin_dashboard(request: Request):
    user = get_current_user(request)

    if user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Forbidden – Admin only")

    return templates.TemplateResponse(
        "admin_dashboard.html",
        {"request": request}
    )


# Get users (AJAX)
@router.get("/get-users")
async def fetch_users(request: Request):
    user = get_current_user(request)
    if user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Forbidden")

    data = await get_all_users()
    return JSONResponse(data)


# Get journal entries (AJAX)
@router.get("/get-entries")
async def fetch_entries(request: Request):
    user = get_current_user(request)
    if user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Forbidden")

    data = await get_all_entries()
    return JSONResponse(data)
