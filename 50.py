import gc
import sys
import weakref


# 1. __slots__ vs regular class memory footprint
class RegularPoint:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y


class SlottedPoint:
    __slots__ = ("x", "y")

    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y


p_reg = RegularPoint(3.0, 4.0)
p_slot = SlottedPoint(3.0, 4.0)

print("--- 1. Memory Comparison (__slots__ vs __dict__) ---")
reg_total = sys.getsizeof(p_reg) + sys.getsizeof(p_reg.__dict__)
slot_total = sys.getsizeof(p_slot)
print(f"RegularPoint size (instance + __dict__): {reg_total} bytes")
print(f"SlottedPoint size (no __dict__):         {slot_total} bytes")

print()

# 2. WeakValueDictionary: Cache that doesn't prevent garbage collection
class Resource:
    def __init__(self, name: str):
        self.name = name

    def __repr__(self) -> str:
        return f"Resource({self.name!r})"


print("--- 2. WeakValueDictionary Cache ---")
cache: weakref.WeakValueDictionary[str, Resource] = weakref.WeakValueDictionary()

res_a = Resource("texture_map.png")
res_b = Resource("audio_track.wav")
cache["tex"] = res_a
cache["audio"] = res_b

print("Cache before deleting res_b:", dict(cache))
del res_b
gc.collect()
print("Cache after deleting res_b: ", dict(cache))

print()

# 3. Detecting and collecting cyclic references with gc
class Node:
    def __init__(self, label: str):
        self.label = label
        self.partner = None


print("--- 3. Cyclic Reference Collection ---")
n1 = Node("A")
n2 = Node("B")
n1.partner = n2
n2.partner = n1  # Reference cycle

ref_n1 = weakref.ref(n1)
print("Weakref alive before deleting cycle?", ref_n1() is not None)
del n1, n2
collected = gc.collect()
print("Objects collected by gc.collect():", collected)
print("Weakref alive after gc.collect()? ", ref_n1() is not None)
