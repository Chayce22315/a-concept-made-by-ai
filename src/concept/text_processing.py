"""Text processing utilities."""

from __future__ import annotations

import re
import unicodedata


def slugify(text: str) -> str:
    """Convert text to a URL-friendly slug."""
    text = unicodedata.normalize("NFKD", text)
    text = text.encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"[^\w\s-]", "", text).strip().lower()
    return re.sub(r"[-\s]+", "-", text)


def truncate(text: str, length: int, suffix: str = "...") -> str:
    """Truncate *text* to at most *length* characters, appending *suffix* if cut."""
    if length < 0:
        raise ValueError("length must be non-negative")
    if len(text) <= length:
        return text
    return text[: length - len(suffix)] + suffix


def word_count(text: str) -> int:
    """Return the number of whitespace-delimited words in *text*."""
    return len(text.split())


def reverse_words(text: str) -> str:
    """Reverse the order of words in *text*."""
    return " ".join(text.split()[::-1])


def camel_to_snake(name: str) -> str:
    """Convert a camelCase or PascalCase name to snake_case."""
    s1 = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", name)
    return re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s1).lower()


def snake_to_camel(name: str, pascal: bool = False) -> str:
    """Convert a snake_case name to camelCase (or PascalCase)."""
    components = name.split("_")
    if pascal:
        return "".join(c.title() for c in components)
    return components[0] + "".join(c.title() for c in components[1:])


def extract_emails(text: str) -> list[str]:
    """Return all email addresses found in *text*."""
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    return re.findall(pattern, text)


def mask_string(text: str, visible: int = 4, mask_char: str = "*") -> str:
    """Mask all but the last *visible* characters of *text*."""
    if len(text) <= visible:
        return text
    return mask_char * (len(text) - visible) + text[-visible:]
