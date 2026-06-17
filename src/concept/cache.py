"""Simple in-memory cache with TTL support."""

from __future__ import annotations

import time
from typing import Any


class CacheEntry:
    """A single cache entry with optional expiration."""

    __slots__ = ("value", "expires_at")

    def __init__(self, value: Any, ttl: float | None = None) -> None:
        self.value = value
        self.expires_at: float | None = time.monotonic() + ttl if ttl is not None else None

    @property
    def expired(self) -> bool:
        if self.expires_at is None:
            return False
        return time.monotonic() > self.expires_at


class SimpleCache:
    """A minimal in-memory key/value cache."""

    def __init__(self, default_ttl: float | None = None, max_size: int = 1024) -> None:
        self._store: dict[str, CacheEntry] = {}
        self._default_ttl = default_ttl
        self._max_size = max_size

    # -- public API ----------------------------------------------------------

    def get(self, key: str, default: Any = None) -> Any:
        """Return the cached value for *key*, or *default* if missing/expired."""
        entry = self._store.get(key)
        if entry is None:
            return default
        if entry.expired:
            del self._store[key]
            return default
        return entry.value

    def set(self, key: str, value: Any, ttl: float | None = None) -> None:
        """Store *value* under *key* with optional *ttl* (seconds)."""
        if len(self._store) >= self._max_size and key not in self._store:
            self._evict()
        effective_ttl = ttl if ttl is not None else self._default_ttl
        self._store[key] = CacheEntry(value, effective_ttl)

    def delete(self, key: str) -> bool:
        """Remove *key* from the cache. Return True if it existed."""
        return self._store.pop(key, None) is not None

    def clear(self) -> None:
        """Remove all entries."""
        self._store.clear()

    def keys(self) -> list[str]:
        """Return all non-expired keys."""
        self._purge_expired()
        return list(self._store.keys())

    def size(self) -> int:
        """Return the number of non-expired entries."""
        self._purge_expired()
        return len(self._store)

    def has(self, key: str) -> bool:
        """Return True if *key* exists and is not expired."""
        entry = self._store.get(key)
        if entry is None:
            return False
        if entry.expired:
            del self._store[key]
            return False
        return True

    # -- internal helpers ----------------------------------------------------

    def _purge_expired(self) -> None:
        expired_keys = [k for k, v in self._store.items() if v.expired]
        for k in expired_keys:
            del self._store[k]

    def _evict(self) -> None:
        """Evict the oldest entry when the cache is full."""
        self._purge_expired()
        if len(self._store) >= self._max_size:
            oldest_key = next(iter(self._store))
            del self._store[oldest_key]
