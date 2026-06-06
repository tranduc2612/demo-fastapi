
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.api.deps import get_current_active_user
from app.models.user import User
from app.schemas.user import UserCreate, UserListResponse, UserResponse, UserUpdate
from app.services.user_service import UserService


router = APIRouter(prefix="/users", tags=["users"])

@router.get("/me", response_model=UserResponse)
async def get_me(current_user: User = Depends(get_current_active_user)) -> User:
    return current_user

@router.put("/me", response_model=UserResponse)
async def update_me(
    data: UserUpdate,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db),
) -> User:
    service = UserService(db)
    return await service.update(current_user, data)

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(
    data: UserCreate,
    db: AsyncSession = Depends(get_db),
) -> User:
    service = UserService(db)
    # if await service.get_by_email(data.email):
    #     raise HTTPException(status_code=400, detail="Email already registered")
    # if await service.get_by_username(data.username):
    #     raise HTTPException(status_code=400, detail="Username already taken")
    return await service.create(data)

@router.put("/update")
def update_user():
    return "User updated successfully"

@router.delete("/delete")
def delete_user():
    return "User deleted successfully"