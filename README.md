# fastapi-rate-limiter

A lightweight, dependency-injected rate limiter + in-memory cache for **FastAPI** apps.
Includes decorators, per-route limits, and unit tests.

## Install (dev)
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest -q
uvicorn example:app --reload
```

## Example
```python
from limiter import limit, MemoryStore
store = MemoryStore()

@limit(store, calls=5, per_seconds=60)
def handler():
    return "ok"
```
