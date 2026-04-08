from fastapi import FastAPI
from app.database import engine, Base
from app.routers import users_router, auth_router, items_router, admin_router  

app = FastAPI(
    title="JWT Auth Lab",
    description="""
    API для аутентификации и авторизации с использованием JWT и OAuth2.
    
    ## Возможности:
    * Регистрация и вход пользователей
    * JWT access/refresh токены
    * Разграничение прав через scopes
    * Роли: admin / user
    """,
    version="1.0.0",
    contact={
        "name": "Goryunova AA",
    },
)

@app.on_event("startup")
async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(users_router)
app.include_router(auth_router)
app.include_router(items_router)
app.include_router(admin_router)   

@app.get("/")
async def root():
    return {"message": "Hello, JWT!"}
