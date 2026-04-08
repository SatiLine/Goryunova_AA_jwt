import pytest
from sqlalchemy import select, delete
from app.models import RefreshToken

@pytest.mark.asyncio
async def test_register_user(client):
    """Тест успешной регистрации пользователя."""
    response = await client.post("/users/", json={
        "email": "reg_test_1@example.com",  
        "password": "secret123"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "reg_test_1@example.com"
    assert "id" in data
    assert "hashed_password" not in data

@pytest.mark.asyncio
async def test_login_success(client):
    """Тест успешного входа и получения токена."""
    email = "login_test_2@example.com"
    await client.post("/users/", json={"email": email, "password": "secret123"})
    
    response = await client.post("/token", data={
        "username": email, 
        "password": "secret123"
    })
    
    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"
    assert "refresh_token" in response.json()

@pytest.mark.asyncio
async def test_access_protected_route_with_token(client, db_session):
    """Тест доступа к защищенному маршруту с валидным токеном."""
    email = "protected_test_3@example.com"
    
    await client.post("/users/", json={"email": email, "password": "secret123"})
    
    login_resp = await client.post("/token", data={
        "username": email, 
        "password": "secret123"
    })
    token = login_resp.json()["access_token"]
    
    response = await client.get("/users/me", headers={"Authorization": f"Bearer {token}"})
    
    assert response.status_code == 200
    assert response.json()["email"] == email
    
    await db_session.execute(delete(RefreshToken))
    await db_session.commit()

@pytest.mark.asyncio
async def test_access_protected_route_no_token(client):
    """Тест доступа к защищенному маршруту БЕЗ токена."""
    response = await client.get("/users/me")
    assert response.status_code == 401

@pytest.mark.asyncio
async def test_login_wrong_password(client):
    """Тест входа с неверным паролем."""
    email = "wrong_pass_test_5@example.com"
    await client.post("/users/", json={"email": email, "password": "secret123"})
    
    response = await client.post("/token", data={
        "username": email, 
        "password": "wrong_password"
    })
    
    assert response.status_code == 401