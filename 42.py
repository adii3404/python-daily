class InventoryCatalog:
    """Custom container implementing Python's sequence, container, and operator protocols."""

    def __init__(self, items=None):
        self._items = list(items) if items else []

    def add_item(self, name: str, price: float):
        self._items.append({"name": name, "price": price})

    def __len__(self) -> int:
        return len(self._items)

    def __bool__(self) -> bool:
        return len(self._items) > 0

    def __getitem__(self, index):
        if isinstance(index, slice):
            return InventoryCatalog(self._items[index])
        return self._items[index]

    def __contains__(self, item_name: str) -> bool:
        return any(item["name"].lower() == item_name.lower() for item in self._items)

    def __iter__(self):
        return iter(self._items)

    def __add__(self, other):
        if not isinstance(other, InventoryCatalog):
            return NotImplemented
        return InventoryCatalog(self._items + other._items)

    def __eq__(self, other) -> bool:
        if not isinstance(other, InventoryCatalog):
            return NotImplemented
        return self._items == other._items

    def __repr__(self) -> str:
        return f"InventoryCatalog(items_count={len(self._items)})"


class Multiplier:
    """Callable class instance (functor) supporting composition and equality."""

    def __init__(self, factor: int):
        self.factor = factor

    def __call__(self, value: int) -> int:
        return value * self.factor

    def __mul__(self, other):
        if isinstance(other, Multiplier):
            return Multiplier(self.factor * other.factor)
        return NotImplemented

    def __repr__(self) -> str:
        return f"Multiplier(factor={self.factor})"


# 1. Container & Operator Protocol Demo
catalog_a = InventoryCatalog()
catalog_a.add_item("Laptop", 1200.0)
catalog_a.add_item("Monitor", 350.0)

catalog_b = InventoryCatalog()
catalog_b.add_item("Desk Mat", 25.0)
catalog_b.add_item("Webcam", 80.0)

combined = catalog_a + catalog_b
print("Combined catalog:", combined)
print("Is combined non-empty?:", bool(combined))
print("Item count (len):", len(combined))
print("First item ([0]):", combined[0])
print("Sliced catalog ([1:3]):", combined[1:3])
print("Is 'Laptop' in combined?:", "Laptop" in combined)
print("Is 'Chair' in combined?:", "Chair" in combined)
print("Catalog A equals Catalog B?:", catalog_a == catalog_b)

print("\nIterating over combined items:")
for item in combined:
    print(f" - {item['name']}: ${item['price']}")

print()

# 2. Callable Dunder (__call__) & Operator (__mul__) Demo
double = Multiplier(2)
triple = Multiplier(3)
sextuple = double * triple
print("Composed callable:", sextuple)
print("triple(10) =", triple(10))
print("sextuple(10) =", sextuple(10))
