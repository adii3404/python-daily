import asyncio
import time


async def fetch_api(endpoint: str, delay: float, semaphore: asyncio.Semaphore) -> dict:
    """Simulates a rate-limited async API request using a semaphore."""
    async with semaphore:
        print(f"[Async] Requesting {endpoint}...")
        await asyncio.sleep(delay)
        if endpoint == "/broken":
            raise RuntimeError(f"503 Service Unavailable at {endpoint}")
        print(f"[Async] Received response from {endpoint}")
        return {"endpoint": endpoint, "status": 200, "delay": delay}


async def slow_operation() -> str:
    await asyncio.sleep(2.0)
    return "Complete"


async def producer(queue: asyncio.Queue, items: list[str]) -> None:
    for item in items:
        await asyncio.sleep(0.05)
        await queue.put(item)
        print(f"[Producer] Enqueued: {item}")
    await queue.put(None)  # Sentinel to signal completion


async def consumer(queue: asyncio.Queue) -> list[str]:
    processed = []
    while True:
        item = await queue.get()
        if item is None:
            queue.task_done()
            break
        await asyncio.sleep(0.08)
        result = item.upper()
        processed.append(result)
        print(f"[Consumer] Processed: {result}")
        queue.task_done()
    return processed


async def main():
    print("--- 1. Rate-Limited Gather with Exception Handling ---")
    semaphore = asyncio.Semaphore(2)  # Max 2 concurrent requests
    start = time.perf_counter()
    results = await asyncio.gather(
        fetch_api("/users", 0.2, semaphore),
        fetch_api("/products", 0.3, semaphore),
        fetch_api("/orders", 0.15, semaphore),
        fetch_api("/broken", 0.1, semaphore),
        return_exceptions=True,
    )
    elapsed = time.perf_counter() - start
    print(f"All 4 requests finished in {elapsed:.3f}s:")
    for r in results:
        if isinstance(r, Exception):
            print(f"  [Error] {r}")
        else:
            print(f"  [OK] {r}")

    print()
    print("--- 2. Handling Async Timeouts ---")
    try:
        await asyncio.wait_for(slow_operation(), timeout=0.3)
    except asyncio.TimeoutError:
        print("Caught expected TimeoutError: operation exceeded 0.3s limit.")

    print()
    print("--- 3. Async Producer-Consumer Queue ---")
    queue: asyncio.Queue = asyncio.Queue()
    _, processed_items = await asyncio.gather(
        producer(queue, ["job-alpha", "job-beta", "job-gamma"]),
        consumer(queue),
    )
    print("Final processed batch:", processed_items)


if __name__ == "__main__":
    asyncio.run(main())
