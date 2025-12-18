import pytest
import asyncio

@pytest.mark.asyncio
async def test_async_function_throws_expected_error(event_loop):
    async def coro():
        await asyncio.sleep(0.1)
        raise ValueError("error")
    
    with pytest.raises(ValueError) as exc_info:
        await coro()
    
    assert str(exc_info.value) == "error"