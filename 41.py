class AppError(Exception):
    """Base application exception."""
    pass

class ValidationError(AppError):
    """Raised when user input fails domain rules."""
    def __init__(self, field: str, message: str):
        super().__init__(f"Validation failed on '{field}': {message}")
        self.field = field

class PaymentGatewayError(AppError):
    """Raised when an external payment provider fails."""
    pass

def process_payment(amount: float, card_number: str) -> str:
    # 1. Validation
    if amount <= 0:
        raise ValidationError("amount", "Amount must be strictly positive")
    if len(card_number) != 16 or not card_number.isdigit():
        raise ValidationError("card_number", "Card number must be exactly 16 digits")

    # 2. Simulated payment gateway failure & exception chaining
    try:
        # Simulate lower-level socket/provider failure
        raise ConnectionResetError("Socket reset by payment processor")
    except ConnectionResetError as err:
        raise PaymentGatewayError("Payment service unreachable") from err

# Test scenarios with try-except-else-finally
test_cases = [
    {"amount": -50.0, "card": "1234567812345678"},
    {"amount": 100.0, "card": "1234invalid"},
    {"amount": 250.0, "card": "1111222233334444"},
]

for idx, case in enumerate(test_cases, 1):
    print(f"--- Test Case #{idx} ---")
    try:
        tx_id = process_payment(case["amount"], case["card"])
    except ValidationError as ve:
        print("Caught ValidationError:", ve)
    except PaymentGatewayError as pe:
        print("Caught PaymentGatewayError:", pe)
        print("  Underlying cause:", repr(pe.__cause__))
    else:
        print("Payment succeeded with ID:", tx_id)
    finally:
        print("Audit: payment attempt logged.")
    print()
