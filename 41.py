import uuid


class AppError(Exception):
    """Base application exception with structured error metadata."""

    error_code = "APP_ERROR"

    def __init__(self, message: str, error_code: str | None = None):
        super().__init__(message)
        if error_code:
            self.error_code = error_code

    def to_dict(self) -> dict:
        return {"error_code": self.error_code, "message": str(self)}


class ValidationError(AppError):
    """Raised when user input fails domain rules."""

    error_code = "VALIDATION_ERROR"

    def __init__(self, field: str, message: str):
        super().__init__(f"Validation failed on '{field}': {message}")
        self.field = field


class InsufficientFundsError(AppError):
    """Raised when account balance is lower than the requested amount."""

    error_code = "INSUFFICIENT_FUNDS"

    def __init__(self, balance: float, required: float):
        super().__init__(
            f"Balance {balance:.2f} is insufficient for charge of {required:.2f}"
        )
        self.balance = balance
        self.required = required


class PaymentGatewayError(AppError):
    """Raised when an external payment provider fails."""

    error_code = "GATEWAY_UNAVAILABLE"


def process_payment(
    amount: float,
    card_number: str,
    account_balance: float = 500.0,
    simulate_network_drop: bool = False,
) -> str:
    # 1. Input validation
    if amount <= 0:
        raise ValidationError("amount", "Amount must be strictly positive")
    if len(card_number) != 16 or not card_number.isdigit():
        raise ValidationError("card_number", "Card number must be exactly 16 digits")

    # 2. Balance check
    if amount > account_balance:
        raise InsufficientFundsError(account_balance, amount)

    # 3. Simulated payment gateway call with exception chaining
    if simulate_network_drop:
        try:
            raise ConnectionResetError("Socket reset by payment processor")
        except ConnectionResetError as err:
            raise PaymentGatewayError("Payment service unreachable") from err

    return f"TXN-{uuid.uuid4().hex[:8].upper()}"


# Test scenarios exercising try-except-else-finally
test_cases = [
    {"amount": -50.0, "card": "1234567812345678", "drop": False},
    {"amount": 100.0, "card": "1234invalid", "drop": False},
    {"amount": 950.0, "card": "1111222233334444", "drop": False},
    {"amount": 250.0, "card": "1111222233334444", "drop": True},
    {"amount": 125.0, "card": "1111222233334444", "drop": False},
]

for idx, case in enumerate(test_cases, 1):
    print(f"--- Test Case #{idx} ---")
    try:
        tx_id = process_payment(
            case["amount"], case["card"], simulate_network_drop=case["drop"]
        )
    except ValidationError as ve:
        print(f"Caught ValidationError ({ve.field}):", ve.to_dict())
    except InsufficientFundsError as ife:
        print("Caught InsufficientFundsError:", ife.to_dict())
    except PaymentGatewayError as pe:
        print("Caught PaymentGatewayError:", pe.to_dict())
        print("  Underlying cause:", repr(pe.__cause__))
    else:
        print("Payment succeeded with ID:", tx_id)
    finally:
        print("Audit: payment attempt logged.")
    print()
