import pytest
import allure
from app import get_json

@pytest.fixture
def event_loop():
    import asyncio
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()

@allure.epic("API Testing")
@allure.feature("Async JSON Client")
class TestGetJSON:

    @allure.story("Weather API")
    @allure.title("Test open-meteo weather API")
    @allure.description("Test public weather API returns data")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.tag("weather", "api")
    @pytest.mark.asyncio
    async def test_weather_api(self):
        url = "https://api.open-meteo.com/v1/forecast?latitude=55.7558&longitude=37.6173&current_weather=true"
        result = await get_json(url)
        assert result is not None
        assert "current_weather" in result
        assert "temperature" in result["current_weather"]

    @allure.story("Weather API")
    @allure.title("Test weather API structure")
    @allure.description("Test weather response contains weather data")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.tag("weather", "structure")
    @pytest.mark.asyncio
    async def test_weather_structure(self):
        url = "https://api.open-meteo.com/v1/forecast?latitude=51.5074&longitude=0.1278&current_weather=true"
        result = await get_json(url)
        assert result is not None
        assert "current_weather" in result
        assert "windspeed" in result["current_weather"]

    @allure.story("Error Handling")
    @allure.title("Test API error response")
    @allure.description("Test function returns None for invalid requests")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.tag("error", "handling")
    @pytest.mark.asyncio
    async def test_api_error(self):
        url = "https://api.open-meteo.com/invalid_endpoint"
        result = await get_json(url)
        assert result is None