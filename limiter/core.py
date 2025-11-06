import time
from typing import Callable
from fastapi import HTTPException

class MemoryStore:
    def __init__(self):
        self.bucket = {}
    def incr(self, key: str, window: int):
        now = int(time.time())
        b = self.bucket.setdefault(key, {})
        cnt, start = b.get(window, (0, now))
        if now - start >= window:
            cnt, start = 0, now
        cnt += 1
        b[window] = (cnt, start)
        return cnt

def limit(store: 'MemoryStore', calls: int, per_seconds: int):
    def decorator(fn: Callable):
        async def wrapper(*args, **kwargs):
            key = fn.__name__
            hits = store.incr(key, per_seconds)
            if hits > calls:
                raise HTTPException(status_code=429, detail="Too Many Requests")
            return await fn(*args, **kwargs)
        return wrapper
    return decorator
