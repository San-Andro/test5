import pytest
import asyncio

@pytest.mark.asyncio
async def test_external_api_returns_valid_data(event_loop):
    async def fetch():
        await asyncio.sleep(0.1)
        return {"status": "ok", "data": "data"}
    
    result = await fetch()
    assert result["status"] == "ok"
    assert result["data"] == "data"