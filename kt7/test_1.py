import pytest
import asyncio

@pytest.mark.asyncio
async def test_async_function_resolves_successfully(event_loop):
    async def coro():
        await asyncio.sleep(0.1)
        return "result"
    
    result = await coro()
    assert result == "result"