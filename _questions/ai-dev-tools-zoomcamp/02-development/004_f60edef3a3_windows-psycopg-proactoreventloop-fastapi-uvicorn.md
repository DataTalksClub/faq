---
id: f60edef3a3
question: On Windows, my FastAPI backend (SQLAlchemy async + psycopg 3) fails with
  “Psycopg cannot use the 'ProactorEventLoop' to run in async mode”. How do I fix
  it?
sort_order: 4
---

Run the course backend in Docker or WSL if it works there. On native Windows, psycopg's async driver requires a selector event loop. With a Uvicorn release supporting a custom loop factory, put this factory in your application package.

```python
# app/event_loop.py
import asyncio

def new_event_loop():
    return asyncio.SelectorEventLoop()
```

Start the server with `uv run uvicorn app.main:app --loop app.event_loop:new_event_loop`, replacing `app.main:app` if your app uses another import path. If your pinned Uvicorn release has no custom loop support, use Docker or WSL.

See [psycopg's Windows event-loop note](https://www.psycopg.org/psycopg3/docs/advanced/async.html) and [Uvicorn's loop documentation](https://www.uvicorn.org/concepts/event-loop/).
