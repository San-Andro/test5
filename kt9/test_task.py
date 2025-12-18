import asyncio
import pytest
import pytest_asyncio
import httpx

API_URL = "http://localhost:8000/api"

# event loop
@pytest_asyncio.fixture
def event_loop():
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()

# тест юзер
@pytest.fixture
def user_data():
    return {
        "username": "gv0zdb",
        "password": "12345",
        "email": "gv0zdb@maybe.com",
        "name": "test user"
    }

# клиент
@pytest_asyncio.fixture
async def client():
    async with httpx.AsyncClient() as c:
        yield c

# токен доступа
@pytest_asyncio.fixture
async def access_token(client, user_data):
    await client.post(f"{API_URL}/registration", json=user_data)
    resp = await client.post(
        f"{API_URL}/login",
        json={"username": user_data["username"], "password": user_data["password"]}
    )
    return resp.json().get("access_token")

# тест регистрации
@pytest.mark.asyncio
async def test_registration(client, user_data):
    response = await client.post(f"{API_URL}/registration", json=user_data)
    assert response.status_code in (201, 409)
    if response.status_code == 201:
        assert "access_token" in response.json()

# тест входа
@pytest.mark.asyncio
async def test_login(client, user_data):
    resp = await client.post(f"{API_URL}/login", json={
        "username": user_data["username"],
        "password": user_data["password"]
    })
    assert resp.status_code == 200
    assert "access_token" in resp.json()

# тест получения профиля
@pytest.mark.asyncio
async def test_get_profile(client, access_token, user_data):
    resp = await client.get(
        f"{API_URL}/profile",
        headers={"Authorization": f"Bearer {access_token}"}
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["username"] == user_data["username"]
    assert body["email"] == user_data["email"]
    assert body["name"] == user_data["name"]

# тест обновления профиля
@pytest.mark.asyncio
async def test_update_profile(client, access_token):
    new_data = {"email": "gv0zdb2@maybe.com", "name": "test user 2"}
    resp = await client.put(
        f"{API_URL}/profile",
        headers={"Authorization": f"Bearer {access_token}"},
        json=new_data
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["email"] == new_data["email"]
    assert body["name"] == new_data["name"]

# тест логина с неправильным паролем
@pytest.mark.asyncio
async def test_login_wrong_password(client, user_data):
    resp = await client.post(f"{API_URL}/login", json={
        "username": user_data["username"],
        "password": "cringe"
    })
    assert resp.status_code == 401