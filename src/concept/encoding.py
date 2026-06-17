"""Encoding and decoding utilities."""

from __future__ import annotations

import base64
import hashlib
import json
import urllib.parse


def base64_encode(data: str | bytes) -> str:
    """Base-64 encode *data*, returning a UTF-8 string."""
    if isinstance(data, str):
        data = data.encode()
    return base64.b64encode(data).decode()


def base64_decode(data: str) -> bytes:
    """Decode a base-64 encoded string back to bytes."""
    return base64.b64decode(data)


def url_encode(params: dict[str, str]) -> str:
    """Encode *params* as a URL query string."""
    return urllib.parse.urlencode(params)


def url_decode(query: str) -> dict[str, list[str]]:
    """Decode a URL query string into a dict."""
    return urllib.parse.parse_qs(query)


def md5_hex(data: str | bytes) -> str:
    """Return the MD5 hex digest of *data*."""
    if isinstance(data, str):
        data = data.encode()
    return hashlib.md5(data).hexdigest()


def sha256_hex(data: str | bytes) -> str:
    """Return the SHA-256 hex digest of *data*."""
    if isinstance(data, str):
        data = data.encode()
    return hashlib.sha256(data).hexdigest()


def json_safe_serialize(obj: object) -> str:
    """Serialize *obj* to JSON, falling back to str() for non-serializable types."""

    def _default(o: object) -> str:
        return str(o)

    return json.dumps(obj, default=_default, ensure_ascii=False)


def json_safe_deserialize(text: str) -> object | None:
    """Deserialize a JSON string, returning None on failure."""
    try:
        return json.loads(text)
    except (json.JSONDecodeError, TypeError):
        return None


def hex_encode(data: str | bytes) -> str:
    """Encode *data* as a hexadecimal string."""
    if isinstance(data, str):
        data = data.encode()
    return data.hex()


def hex_decode(data: str) -> bytes:
    """Decode a hexadecimal string back to bytes."""
    return bytes.fromhex(data)


def rot13(text: str) -> str:
    """Apply ROT13 encoding to *text*."""
    result: list[str] = []
    for ch in text:
        if "a" <= ch <= "z":
            result.append(chr((ord(ch) - ord("a") + 13) % 26 + ord("a")))
        elif "A" <= ch <= "Z":
            result.append(chr((ord(ch) - ord("A") + 13) % 26 + ord("A")))
        else:
            result.append(ch)
    return "".join(result)
