"""Database access for the shop."""

import sqlite3
from contextlib import contextmanager

DB_PATH = "shop.db"


@contextmanager
def connect(path: str = DB_PATH):
    """Open a connection, commit on success and always close it."""
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    try:
        yield connection
        connection.commit()
    finally:
        connection.close()


def get_customer(connection, customer_id: int):
    """Return one customer row, or None when there is no such customer."""
    return connection.execute(
        "SELECT id, name, email FROM customers WHERE id = ?", (customer_id,)
    ).fetchone()


def get_customers(connection, customer_ids: list[int]) -> dict[int, sqlite3.Row]:
    """Return many customers with one query, keyed by id."""
    if not customer_ids:
        return {}
    marks = ",".join("?" * len(customer_ids))
    rows = connection.execute(
        f"SELECT id, name, email FROM customers WHERE id IN ({marks})", customer_ids
    )
    return {row["id"]: row for row in rows}
