from enum import Enum, Flag, IntEnum, auto
from typing import Literal, Protocol, TypedDict


# 1. Enum & IntEnum: Type-safe constants
class OrderStatus(Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    SHIPPED = "shipped"
    DELIVERED = "delivered"


class Priority(IntEnum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3


# 2. Flag: Bitwise combinable permissions
class Permission(Flag):
    READ = auto()
    WRITE = auto()
    EXECUTE = auto()
    ADMIN = READ | WRITE | EXECUTE


# 3. TypedDict & Protocol: Structural typing
class OrderRecord(TypedDict):
    order_id: int
    status: str
    channel: Literal["web", "mobile", "api"]


class Notifier(Protocol):
    def send(self, recipient: str, message: str) -> None:
        ...


class EmailNotifier:
    def send(self, recipient: str, message: str) -> None:
        print(f"[Email -> {recipient}] {message}")


def notify_order(notifier: Notifier, record: OrderRecord) -> None:
    notifier.send(
        "customer@example.com",
        f"Order #{record['order_id']} via {record['channel']} is {record['status']}",
    )


print("--- 1. Enum & IntEnum ---")
status = OrderStatus.SHIPPED
print("Status:", status.name, "->", status.value)
print("Priority comparison (HIGH > LOW):", Priority.HIGH > Priority.LOW)

print("\n--- 2. Flag Permissions ---")
editor_perms = Permission.READ | Permission.WRITE
print("Editor permissions:", editor_perms)
print("Can write?:", Permission.WRITE in editor_perms)
print("Can execute?:", Permission.EXECUTE in editor_perms)
print("Is ADMIN superset of editor?:", editor_perms in Permission.ADMIN)

print("\n--- 3. Protocol & TypedDict ---")
order: OrderRecord = {
    "order_id": 4042,
    "status": OrderStatus.DELIVERED.value,
    "channel": "web",
}
notify_order(EmailNotifier(), order)
