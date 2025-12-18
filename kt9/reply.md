```markdown
# Отчёт по тестированию веб-приложения
```
```markdown
### Код тестирования ( test_task.py ):
```
``` python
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
```
```markdown
### Запуск тестов:
```
```bash
pytest
```
```markdown
### Результаты:
```
```bash
==================================================================== test session starts =====================================================================
platform win32 -- Python 3.13.7, pytest-8.4.2, pluggy-1.6.0
rootdir: C:\Users\d4r14\OneDrive\Desktop\studies\Testing\testing2611\kt9
plugins: allure-pytest-2.15.0, anyio-4.11.0, aiohttp-1.1.0, asyncio-1.3.0, cov-7.0.0, html-4.1.1, metadata-3.1.1
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 5 items                                                                                                                                              
plugins: allure-pytest-2.15.0, anyio-4.11.0, aiohttp-1.1.0, asyncio-1.3.0, cov-7.0.0, html-4.1.1, metadata-3.1.1
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 5 items                                                                                                                                              

test_task.py .....                                                                                                                                      [100%] 

===================================================================== 5 passed in 2.77s ====================================================================== 
```
```markdown
### Все тесты прошли успешно ( 5/5 )
```
```markdown
### Ошибок и предупреждений не найдено
```
```markdown
### Возможные рекомендации:
- Добавить больше тестов для проверки других функций, например выход из системы, сброс пароля и подобные
- Добавить проверку безопасности и конфиденциальности данных: шифрование токенов и паролей, защита от CSRF-атак, проверка прав доступа
- Добавить в тесты проверку разных вариантов входных данных: неверные или пустые значения, специальные символы или длинные строки  
- Добавить проверку отсутствия соединения, недоступности сервера, превышение лимита запросов
```