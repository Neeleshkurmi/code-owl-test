"""Prices are integers in cents."""


def percent_of(cents: int, percent: int) -> int:
    """Return percent % of an amount, rounded to the nearest cent."""
    return (cents * percent + 50) // 100


def format_cents(cents: int) -> str:
    return f"${cents // 100}.{cents % 100:02d}"
