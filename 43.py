from functools import lru_cache, partial, reduce, singledispatch
import time


# 1. lru_cache: Memoization for expensive recursive computations
@lru_cache(maxsize=None)
def fibonacci(n: int) -> int:
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


print("--- 1. functools.lru_cache ---")
start = time.perf_counter()
fib_35 = fibonacci(35)
elapsed = time.perf_counter() - start
print(f"fibonacci(35) = {fib_35} (computed in {elapsed:.6f}s)")
print("Cache stats:", fibonacci.cache_info())

print()

# 2. partial: Pre-filling function arguments to create specialized helpers
def apply_tax(price: float, tax_rate: float, discount: float = 0.0) -> float:
    discounted = price * (1 - discount)
    return round(discounted * (1 + tax_rate), 2)


gst_18 = partial(apply_tax, tax_rate=0.18)
gst_18_member = partial(apply_tax, tax_rate=0.18, discount=0.10)

print("--- 2. functools.partial ---")
print("Standard price (1000) with 18% GST:", gst_18(1000))
print("Member price (1000) with 10% off + 18% GST:", gst_18_member(1000))

print()

# 3. reduce: Cumulative aggregation across a sequence
transactions = [250.0, -40.0, 120.5, -15.5, 85.0]
net_balance = reduce(lambda acc, val: acc + val, transactions, 0.0)
print("--- 3. functools.reduce ---")
print("Transactions:", transactions)
print("Net balance:", net_balance)

print()

# 4. singledispatch: Type-based function overloading
@singledispatch
def serialize(value) -> str:
    return f"<Unsupported type: {type(value).__name__}>"


@serialize.register(int)
def _(value: int) -> str:
    return f"INT({value})"


@serialize.register(list)
def _(value: list) -> str:
    return "LIST[" + ", ".join(str(v) for v in value) + "]"


@serialize.register(dict)
def _(value: dict) -> str:
    pairs = ", ".join(f"{k}={v}" for k, v in value.items())
    return f"DICT{{{pairs}}}"


print("--- 4. functools.singledispatch ---")
for sample in [42, [1, 2, 3], {"lang": "Python", "day": 43}, {10, 20}]:
    print(f"  {sample!r} -> {serialize(sample)}")
