class InventoryCatalog:
    """Custom container implementing Python's sequence and container protocols."""

    def __init__(self):
        self._items = []

    def add_item(self, name: str, price: float):
        self._items.append({"name": name, "price": price})

    def __len__(self) -> int:
        return len(self._items)

    def __getitem__(self, index):
        return self._items[index]

    def __contains__(self, item_name: str) -> bool:
        return any(item["name"].lower() == item_name.lower() for item in self._items)

    def __iter__(self):
        return iter(self._items)

    def __repr__(self) -> str:
        return f"InventoryCatalog(items_count={len(self._items)})"


class Multiplier:
    """Callable class instance (functor)."""

    def __init__(self, factor: int):
        self.factor = factor

    def __call__(self, value: int) -> int:
        return value * self.factor


# 1. Container Protocol Demo
catalog = InventoryCatalog()
catalog.add_item("Laptop", 1200.0)
catalog.add_item("Monitor", 350.0)
catalog.add_item("Desk Mat", 25.0)

print("Catalog info:", catalog)
print("Item count (len):", len(catalog))
print("First item ([0]):", catalog[0])
print("Is 'Laptop' in catalog?:", "Laptop" in catalog)
print("Is 'Chair' in catalog?:", "Chair" in catalog)

print("\nIterating over items:")
for item in catalog:
    print(f" - {item['name']}: ${item['price']}")

print()

# 2. Callable Dunder (__call__) Demo
triple = Multiplier(3)
print("Multiplier callable instance factor:", triple.factor)
print("triple(10) =", triple(10))
print("triple(25) =", triple(25))
