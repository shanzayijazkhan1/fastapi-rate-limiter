import pytest
from limiter.core import limit, MemoryStore
import asyncio

def test_limit():
    store = MemoryStore()
    @limit(store, calls=2, per_seconds=60)
    async def f():
        return "ok"
    async def run():
        assert await f() == "ok"
        assert await f() == "ok"
        with pytest.raises(Exception):
            await f()
    asyncio.run(run())
