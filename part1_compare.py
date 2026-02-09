import asyncio
import time
from multiprocessing import Pool

import aiohttp
import requests


URL = "https://httpbin.org/delay/2"
N = 5


# --------- ASYNC (aiohttp) ----------
async def _fetch(session, url: str):
    async with session.get(url) as resp:
        return resp.status

async def async_requests():
    t0 = time.perf_counter()
    async with aiohttp.ClientSession() as session:
        tasks = [_fetch(session, URL) for _ in range(N)]
        statuses = await asyncio.gather(*tasks)
    t1 = time.perf_counter()
    print(f"[ASYNC aiohttp] statuses={statuses} | time={t1 - t0:.3f}s")


# --------- SYNC (requests) ----------
def sync_requests():
    t0 = time.perf_counter()
    statuses = []
    for _ in range(N):
        r = requests.get(URL, timeout=20)
        statuses.append(r.status_code)
    t1 = time.perf_counter()
    print(f"[SYNC requests] statuses={statuses} | time={t1 - t0:.3f}s")


# --------- MULTIPROCESSING ----------
def _mp_one(_):
    r = requests.get(URL, timeout=20)
    return r.status_code

def multiprocessing_requests():
    t0 = time.perf_counter()
    with Pool(processes=N) as pool:
        statuses = pool.map(_mp_one, range(N))
    t1 = time.perf_counter()
    print(f"[MULTIPROC] statuses={statuses} | time={t1 - t0:.3f}s")


if __name__ == "__main__":
    sync_requests()
    asyncio.run(async_requests())
    multiprocessing_requests()
