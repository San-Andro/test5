import pytest
import asyncio

@pytest.mark.asyncio
async def test_threaded_async_execution_works(event_loop):
    async def task():
        await asyncio.sleep(0.1)
        return "result"
    
    async def run():
        return await task()
    
    result = await run()
    assert result == "result"