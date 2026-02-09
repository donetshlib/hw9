import time
import asyncio
from fastapi import FastAPI

app = FastAPI()


@app.get("/blocking")
async def blocking():
    # намеренно блокируем event loop
    time.sleep(2)
    return {"type": "blocking", "slept": 2}


@app.get("/non-blocking")
async def non_blocking():
    # НЕ блокируем event loop
    await asyncio.sleep(2)
    return {"type": "non-blocking", "slept": 2}
