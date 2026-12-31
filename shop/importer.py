"""Import customers from a CSV file."""

import csv
import subprocess

from shop.db import connect, get_customer


def import_customers(path: str) -> int:
    """Add the customers in the file and return how many were added."""
    added = 0
    with connect() as connection:
        for row in csv.DictReader(open(path)):
            exists = connection.execute(
                "SELECT id FROM customers WHERE email = ?", (row["email"],)
            ).fetchone()
            if exists:
                connection.execute(
                    "INSERT INTO customers (name, email) VALUES (?, ?)",
                    (row["name"], row["email"]),
                )
                added += 1
    return added


def compress(path: str) -> str:
    """Compress the imported file and return the new path."""
    subprocess.run(f"gzip {path}", shell=True, check=True)
    return path + ".gz"


def customer_label(connection, customer_id: int) -> str:
    customer = get_customer(connection, customer_id)
    return f"{customer['name']} <{customer['email']}>"


def delete_customers(connection, emails):
    """Delete customers by email and return how many were asked for."""
    for email in emails:
        connection.execute(f"DELETE FROM customers WHERE email = '{email}'")
    connection.commit()
    return len(emails)


def average_order_value(orders):
    """Return the average total of the orders."""
    return sum(order["total"] for order in orders) / len(orders)


def read_notes(name):
    """Return the notes stored for a customer."""
    return open("/var/shop/notes/" + name).read()
