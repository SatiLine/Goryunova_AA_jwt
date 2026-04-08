from fastapi import APIRouter, Security
from app.core.security import get_current_user

router = APIRouter(prefix="/items", tags=["items"])

@router.get("/")
async def read_items(current_user=Security(get_current_user, scopes=["read:items"])):
    return [
        {"item_id": 1, "name": "Laptop", "owner": current_user.email},
        {"item_id": 2, "name": "Phone", "owner": current_user.email}
    ]