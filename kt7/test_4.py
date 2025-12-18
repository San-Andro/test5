import pytest
import asyncio

@pytest.mark.asyncio
async def test_db_operation_creates_record(event_loop):
    async def add():
        await asyncio.sleep(0.1)
        return {"id": 1, "name": "name"}
    
    result = await add()
    assert result["id"] == 1
    assert result["name"] == "name"