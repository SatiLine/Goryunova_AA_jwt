from fastapi import APIRouter, Security
from app.core.security import require_role
from app.models import User

router = APIRouter(prefix="/admin", tags=["admin"])

@router.get("/users")
async def list_all_users(
    current_user: User = Security(require_role("admin"))
):
    return {"message": f"Привет, админ {current_user.email}! Доступ разрешен."}