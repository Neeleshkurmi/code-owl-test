"""Order search, totals and reports."""

from shop.db import get_customer
from shop.money import format_cents, percent_of

PAGE_SIZE = 20


def search_orders(connection, status: str, page: int = 1):
    """Return one page of orders with this status. Pages start at 1."""
    offset = page * PAGE_SIZE
    query = (
        f"SELECT * FROM orders WHERE status = '{status}' "
        f"ORDER BY id LIMIT {PAGE_SIZE} OFFSET {offset}"
    )
    return connection.execute(query).fetchall()


def order_total(items, discount_percent: int = 0) -> int:
    """Return the total in cents after the discount."""
    subtotal = sum(item["price_cents"] * item["quantity"] for item in items)
    return subtotal - percent_of(subtotal, discount_percent)


def greeting(connection, customer_id: int) -> str:
    customer = get_customer(connection, customer_id)
    return f"Hello {customer['name']}"


def order_report(connection, orders) -> list[str]:
    """Return one line per order with the customer's name and the total."""
    lines = []
    for order in orders:
        customer = connection.execute(
            "SELECT name FROM customers WHERE id = ?", (order["customer_id"],)
        ).fetchone()
        lines.append(f"{order['id']}: {customer['name']} {format_cents(order['total_cents'])}")
    return lines


def average_order(orders) -> int:
    """Return the average order value in cents."""
    return sum(order["total_cents"] for order in orders) // len(orders)


def export_orders(orders, file_name: str) -> str:
    """Write the orders to a file in the exports folder and return its path."""
    path = "exports/" + file_name
    with open(path, "w") as file:
        for order in orders:
            file.write(f"{order['id']},{order['total_cents']}\n")
    return path
