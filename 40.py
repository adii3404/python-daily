import asyncio
import time

async def fetch_api(endpoint: str, delay: float) -> dict:
    print(f"[Async] Requesting {endpoint}...")
    await asyncio.sleep(delay)
    print(f"[Async] Received response from {endpoint}")
    return {"endpoint": endpoint, "status": 200, "delay": delay}

async def slow_operation() -> str:
    await asyncio.sleep(2.0)
    return "Complete"

async def main():
    print("--- 1. Concurrent Coroutines with asyncio.gather ---")
    start = time.perf_counter()
    results = await asyncio.gather(
        fetch_api("/users", 0.3),
        fetch_api("/products", 0.5),
        fetch_api("/orders", 0.2),
    )
    elapsed = time.perf_counter() - start
    print(f"All 3 endpoints resolved in {elapsed:.3f}s (concurrently)!")
    for r in results:
        print(" ", r)

    print()
    print("--- 2. Handling Async Timeouts ---")
    try:
        await asyncio.wait_for(slow_operation(), timeout=0.5)
    except asyncio.TimeoutError:
        print("Caught expected TimeoutError: operation exceeded 0.5s limit.")

if __name__ == "__main__":
    asyncio.run(main())
