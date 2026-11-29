import time
from concurrent.futures import ThreadPoolExecutor, as_completed

def fetch_data(task_id: int, delay: float) -> dict:
    """Simulates fetching data from an external service or performing I/O."""
    print(f"Task {task_id}: started (simulated delay: {delay:.2f}s)...")
    time.sleep(delay)
    if task_id == 4:
        raise ValueError("Simulated network timeout for task 4")
    return {"id": task_id, "status": "success", "delay": delay}

def double_number(n: int) -> int:
    return n * 2

# 1. executor.map: Parallel ordered mapping
print("--- 1. ThreadPoolExecutor.map (Ordered) ---")
with ThreadPoolExecutor(max_workers=3) as executor:
    inputs = [10, 20, 30, 40, 50]
    doubled_results = list(executor.map(double_number, inputs))
    print("Mapped results:", doubled_results)

print()

# 2. executor.submit with as_completed and robust exception handling
print("--- 2. ThreadPoolExecutor with as_completed (First-finished) ---")
tasks = [(1, 0.2), (2, 0.4), (3, 0.1), (4, 0.15), (5, 0.25)]

completed_records = []
failed_records = []

start_time = time.perf_counter()

with ThreadPoolExecutor(max_workers=4) as executor:
    future_to_task = {
        executor.submit(fetch_data, tid, delay): tid for tid, delay in tasks
    }

    for future in as_completed(future_to_task):
        task_id = future_to_task[future]
        try:
            result = future.result()
            completed_records.append(result)
            print(f"Task {task_id}: finished successfully -> {result}")
        except Exception as e:
            failed_records.append({"id": task_id, "error": str(e)})
            print(f"Task {task_id}: caught exception -> {e}")

total_elapsed = time.perf_counter() - start_time
print()
print(f"Total concurrent execution time: {total_elapsed:.3f}s")
print(f"Successful tasks count: {len(completed_records)}")
print(f"Failed tasks count: {len(failed_records)}")
