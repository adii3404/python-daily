import logging
import sys
import unittest


# 1. Structured Logger Setup
def create_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
            datefmt="%H:%M:%S",
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    return logger


logger = create_logger("DiscountEngine")


def calculate_final_price(price: float, discount_pct: float) -> float:
    if price < 0:
        logger.error("Rejected negative price: %s", price)
        raise ValueError("Price cannot be negative")
    if not (0 <= discount_pct <= 100):
        logger.warning("Invalid discount percentage: %s", discount_pct)
        raise ValueError("Discount must be between 0 and 100")

    final_price = round(price * (1 - discount_pct / 100), 2)
    logger.info("Calculated price %.2f with %.1f%% off -> %.2f", price, discount_pct, final_price)
    return final_price


# 2. Unit Tests with subTest and assertRaises
class TestDiscountEngine(unittest.TestCase):
    def test_valid_discounts(self):
        cases = [
            (100.0, 0, 100.0),
            (250.0, 20, 200.0),
            (99.99, 10, 89.99),
            (50.0, 100, 0.0),
        ]
        for price, pct, expected in cases:
            with self.subTest(price=price, discount=pct):
                self.assertEqual(calculate_final_price(price, pct), expected)

    def test_invalid_inputs_raise_value_error(self):
        with self.assertRaises(ValueError):
            calculate_final_price(-10.0, 15)
        with self.assertRaises(ValueError):
            calculate_final_price(100.0, 120)


if __name__ == "__main__":
    print("--- Running Discount Engine with Logging & Unit Tests ---")
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestDiscountEngine)
    runner = unittest.TextTestRunner(stream=sys.stdout, verbosity=2)
    result = runner.run(suite)
    sys.exit(0 if result.wasSuccessful() else 1)
