"""Tests for concept.cache."""

import time

from concept.cache import CacheEntry, SimpleCache


class TestCacheEntry:
    def test_no_ttl_never_expires(self):
        entry = CacheEntry("val")
        assert entry.expired is False
        assert entry.value == "val"
        assert entry.expires_at is None

    def test_with_ttl_not_yet_expired(self):
        entry = CacheEntry("val", ttl=60)
        assert entry.expired is False
        assert entry.expires_at is not None

    def test_with_zero_ttl_expires_immediately(self):
        entry = CacheEntry("val", ttl=0)
        time.sleep(0.01)
        assert entry.expired is True


class TestSimpleCacheGetSet:
    def test_set_and_get(self):
        c = SimpleCache()
        c.set("k", 42)
        assert c.get("k") == 42

    def test_get_missing_returns_default(self):
        c = SimpleCache()
        assert c.get("nope") is None
        assert c.get("nope", "fallback") == "fallback"

    def test_overwrite_value(self):
        c = SimpleCache()
        c.set("k", 1)
        c.set("k", 2)
        assert c.get("k") == 2

    def test_expired_entry_returns_default(self):
        c = SimpleCache()
        c.set("k", "val", ttl=0)
        time.sleep(0.01)
        assert c.get("k") is None


class TestSimpleCacheDelete:
    def test_delete_existing(self):
        c = SimpleCache()
        c.set("k", 1)
        assert c.delete("k") is True
        assert c.get("k") is None

    def test_delete_missing(self):
        c = SimpleCache()
        assert c.delete("missing") is False


class TestSimpleCacheClear:
    def test_clear(self):
        c = SimpleCache()
        c.set("a", 1)
        c.set("b", 2)
        c.clear()
        assert c.size() == 0


class TestSimpleCacheKeys:
    def test_keys_excludes_expired(self):
        c = SimpleCache()
        c.set("keep", 1)
        c.set("expire", 2, ttl=0)
        time.sleep(0.01)
        assert c.keys() == ["keep"]


class TestSimpleCacheSize:
    def test_size(self):
        c = SimpleCache()
        assert c.size() == 0
        c.set("a", 1)
        c.set("b", 2)
        assert c.size() == 2


class TestSimpleCacheHas:
    def test_has_existing(self):
        c = SimpleCache()
        c.set("k", 1)
        assert c.has("k") is True

    def test_has_missing(self):
        c = SimpleCache()
        assert c.has("nope") is False

    def test_has_expired(self):
        c = SimpleCache()
        c.set("k", 1, ttl=0)
        time.sleep(0.01)
        assert c.has("k") is False


class TestSimpleCacheEviction:
    def test_evict_oldest_when_full(self):
        c = SimpleCache(max_size=2)
        c.set("a", 1)
        c.set("b", 2)
        c.set("c", 3)  # should evict "a"
        assert c.get("a") is None
        assert c.get("b") == 2
        assert c.get("c") == 3


class TestSimpleCacheDefaultTTL:
    def test_default_ttl(self):
        c = SimpleCache(default_ttl=0)
        c.set("k", "val")
        time.sleep(0.01)
        assert c.get("k") is None

    def test_override_default_ttl(self):
        c = SimpleCache(default_ttl=0)
        c.set("k", "val", ttl=60)
        assert c.get("k") == "val"
