import asyncio
import time
import httpx

BASE = "http://127.0.0.1:8000"
N = 5


async def hit(client: httpx.AsyncClient, url: str):
    r = await client.get(url, timeout=10)
    return r.status_code


async def run_batch(path: str):
    url = BASE + path
    t0 = time.perf_counter()
    async with httpx.AsyncClient() as client:
        tasks = [hit(client, url) for _ in range(N)]
        statuses = await asyncio.gather(*tasks)
    t1 = time.perf_counter()
    print(f"{path} -> statuses={statuses} | total_time={t1 - t0:.3f}s")


async def main():
    await run_batch("/blocking")
    await run_batch("/non-blocking")


if __name__ == "__main__":
    asyncio.run(main())
