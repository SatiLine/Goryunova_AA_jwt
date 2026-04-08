from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import timedelta, datetime

from app.core.logging_config import logger  
from app import schemas
from app.models import User, RefreshToken
from app.database import get_db
from app.core.security import (
    verify_password, 
    create_access_token,
    create_refresh_token,
    verify_refresh_token
)
from app.config import settings

router = APIRouter(tags=["authentication"])

@router.post(
    "/token",
    response_model=schemas.Token,
    summary="Получить JWT-токены",
    description="""
    Аутентификация пользователя по email и паролю.
    
    Возвращает:
    * `access_token` — для доступа к защищённым ресурсам (срок: 30 мин)
    * `refresh_token` — для обновления access_token (срок: 7 дней)
    """,
)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(get_db)
):
    logger.info(f"Попытка входа: {form_data.username}")

    result = await db.execute(select(User).where(User.email == form_data.username))
    user = result.scalar_one_or_none()

    if not user or not verify_password(form_data.password, user.hashed_password):
        logger.warning(f" Неудачный вход: {form_data.username}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    logger.success(f" Успешный вход: {user.email}")

    access_token_expires = timedelta(minutes=settings.access_token_expire_minutes)
    access_token = create_access_token(
        data={"sub": user.email, "scopes": user.scopes, "role": user.role},
        expires_delta=access_token_expires
    )

    refresh_token_expires = timedelta(days=7)
    refresh_token_value = create_refresh_token(
        data={"sub": user.email},
        expires_delta=refresh_token_expires
    )

    db_refresh = RefreshToken(
        token=refresh_token_value,
        user_id=user.id,
        expires_at=datetime.utcnow() + refresh_token_expires
    )
    db.add(db_refresh)
    await db.commit()

    return {
        "access_token": access_token, 
        "token_type": "bearer",
        "refresh_token": refresh_token_value
    }


@router.post("/refresh", response_model=schemas.Token)
async def refresh_token(
    refresh_token: str,
    db: AsyncSession = Depends(get_db)
):
    logger.info("Запрос на обновление токена")
    user = await verify_refresh_token(refresh_token, db)
    logger.success(f"Токен обновлён для: {user.email}")
    
    access_token_expires = timedelta(minutes=settings.access_token_expire_minutes)
    access_token = create_access_token(
        data={"sub": user.email, "scopes": user.scopes},
        expires_delta=access_token_expires
    )

    return {
        "access_token": access_token, 
        "token_type": "bearer",
        "refresh_token": refresh_token
    }