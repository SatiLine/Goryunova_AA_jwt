from fastapi import FastAPI
from app.database import engine, Base
from app.routers import users_router, auth_router, items_router, admin_router  

app = FastAPI(title="JWT Auth Lab")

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
