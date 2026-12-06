from abc import ABC, abstractmethod


# 1. Abstract Base Class defining the pricing strategy contract
class PricingStrategy(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        """Human-readable name of the pricing strategy."""

    @abstractmethod
    def apply(self, subtotal: float) -> float:
        """Return final total after applying strategy rules."""


class RegularPricing(PricingStrategy):
    @property
    def name(self) -> str:
        return "Standard Pricing"

    def apply(self, subtotal: float) -> float:
        return round(subtotal, 2)


class PercentageDiscount(PricingStrategy):
    def __init__(self, percent: float):
        self.percent = percent

    @property
    def name(self) -> str:
        return f"{self.percent:.0f}% Seasonal Discount"

    def apply(self, subtotal: float) -> float:
        return round(subtotal * (1 - self.percent / 100), 2)


class FlatCouponDiscount(PricingStrategy):
    def __init__(self, amount: float, min_spend: float):
        self.amount = amount
        self.min_spend = min_spend

    @property
    def name(self) -> str:
        return f"Flat ${self.amount:.0f} Off (min ${self.min_spend:.0f})"

    def apply(self, subtotal: float) -> float:
        if subtotal >= self.min_spend:
            return round(max(0.0, subtotal - self.amount), 2)
        return round(subtotal, 2)


# 2. Context class using interchangeable strategies
class ShoppingCart:
    def __init__(self, strategy: PricingStrategy | None = None):
        self.items: list[tuple[str, float]] = []
        self.strategy = strategy or RegularPricing()

    def add_item(self, title: str, price: float) -> None:
        self.items.append((title, price))

    def set_strategy(self, strategy: PricingStrategy) -> None:
        self.strategy = strategy

    def checkout(self) -> None:
        subtotal = sum(price for _, price in self.items)
        final_total = self.strategy.apply(subtotal)
        print(f"Strategy: {self.strategy.name}")
        print(f"  Subtotal: ${subtotal:.2f} -> Final Total: ${final_total:.2f}")


# Demonstration
cart = ShoppingCart()
cart.add_item("Mechanical Keyboard", 120.0)
cart.add_item("USB-C Dock", 80.0)
cart.add_item("Mouse Pad", 25.0)

print("--- Strategy Pattern Checkout Demo ---")
for strategy in [
    RegularPricing(),
    PercentageDiscount(15),
    FlatCouponDiscount(amount=50.0, min_spend=200.0),
]:
    cart.set_strategy(strategy)
    cart.checkout()
