from fastapi import FastAPI
from limiter.core import limit, MemoryStore

app = FastAPI()
store = MemoryStore()

@app.get("/ping")
async def ping():
    return {"ok": True}

@app.get("/limited")
@limit(store, calls=3, per_seconds=30)
async def limited():
    return {"ok": True, "note": "This route is rate-limited."}
