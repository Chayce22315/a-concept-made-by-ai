"""Input validation helpers."""

from __future__ import annotations

import re
from datetime import date, datetime
from typing import Any


def is_email(value: str) -> bool:
    """Return True if *value* looks like a valid email address."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, value))


def is_url(value: str) -> bool:
    """Return True if *value* looks like a valid HTTP(S) URL."""
    pattern = r"^https?://[^\s/$.?#].[^\s]*$"
    return bool(re.match(pattern, value))


def is_ipv4(value: str) -> bool:
    """Return True if *value* is a valid IPv4 address."""
    parts = value.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        if not part.isdigit():
            return False
        num = int(part)
        if num < 0 or num > 255:
            return False
        if part != str(num):  # no leading zeros
            return False
    return True


def is_iso_date(value: str) -> bool:
    """Return True if *value* is an ISO-8601 date (YYYY-MM-DD)."""
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def is_between(value: float, lo: float, hi: float, inclusive: bool = True) -> bool:
    """Return True if *value* is between *lo* and *hi*."""
    if inclusive:
        return lo <= value <= hi
    return lo < value < hi


def is_non_empty_string(value: Any) -> bool:
    """Return True if *value* is a non-empty string."""
    return isinstance(value, str) and len(value.strip()) > 0


def is_positive_int(value: Any) -> bool:
    """Return True if *value* is a positive integer."""
    return isinstance(value, int) and not isinstance(value, bool) and value > 0


def parse_date(value: str, fmt: str = "%Y-%m-%d") -> date | None:
    """Parse *value* into a date, returning None on failure."""
    try:
        return datetime.strptime(value, fmt).date()
    except (ValueError, TypeError):
        return None


def sanitize_string(value: str) -> str:
    """Strip leading/trailing whitespace and collapse internal whitespace."""
    return re.sub(r"\s+", " ", value.strip())


def validate_password_strength(password: str) -> dict[str, bool]:
    """Check password strength, returning a dict of criteria results."""
    return {
        "min_length": len(password) >= 8,
        "has_upper": bool(re.search(r"[A-Z]", password)),
        "has_lower": bool(re.search(r"[a-z]", password)),
        "has_digit": bool(re.search(r"\d", password)),
        "has_special": bool(re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)),
    }
