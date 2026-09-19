"""Tests for thread-safe LRU cache."""

import threading
import unittest
from lru_cache import LRUCache


class TestLRUBasics(unittest.TestCase):
    def test_get_miss(self):
        cache = LRUCache(3)
        self.assertIsNone(cache.get(1))

    def test_put_and_get(self):
        cache = LRUCache(3)
        cache.put(1, "a")
        cache.put(2, "b")
        self.assertEqual(cache.get(1), "a")
        self.assertEqual(cache.get(2), "b")

    def test_overwrite(self):
        cache = LRUCache(3)
        cache.put(1, "a")
        cache.put(1, "b")
        self.assertEqual(cache.get(1), "b")
        self.assertEqual(cache.size(), 1)

    def test_eviction_on_capacity(self):
        cache = LRUCache(3)
        cache.put(1, "a")
        cache.put(2, "b")
        cache.put(3, "c")
        cache.put(4, "d")  # evicts 1
        self.assertIsNone(cache.get(1))
        self.assertEqual(cache.size(), 3)

    def test_lru_order_after_get(self):
        cache = LRUCache(3)
        cache.put(1, "a")
        cache.put(2, "b")
        cache.put(3, "c")
        cache.get(1)  # make 1 most recent
        cache.put(4, "d")  # evicts 2 (LRU)
        self.assertEqual(cache.get(1), "a")
        self.assertIsNone(cache.get(2))
        self.assertEqual(cache.get(3), "c")
        self.assertEqual(cache.get(4), "d")

    def test_evict(self):
        cache = LRUCache(3)
        cache.put(1, "a")
        cache.put(2, "b")
        key, val = cache.evict()
        self.assertEqual(key, 1)
        self.assertEqual(val, "a")
        self.assertEqual(cache.size(), 1)

    def test_evict_empty(self):
        cache = LRUCache(3)
        with self.assertRaises(RuntimeError):
            cache.evict()

    def test_contains(self):
        cache = LRUCache(3)
        cache.put(1, "a")
        self.assertTrue(cache.contains(1))
        self.assertFalse(cache.contains(2))

    def test_clear(self):
        cache = LRUCache(3)
        cache.put(1, "a")
        cache.put(2, "b")
        cache.clear()
        self.assertEqual(cache.size(), 0)
        self.assertRaises(RuntimeError, cache.evict)

    def test_repr(self):
        cache = LRUCache(3)
        cache.put(1, "a")
        cache.put(2, "b")
        cache.get(1)  # refresh recency
        s = repr(cache)
        self.assertIn("cap=3", s)
        self.assertIn("size=2", s)
        self.assertIn("order=[2, 1]", s)

    def test_capacity_zero(self):
        with self.assertRaises(ValueError):
            LRUCache(0)


class TestThreadSafety(unittest.TestCase):
    def test_concurrent_get_put(self):
        cache = LRUCache(100)
        errors = []

        def writer(start):
            try:
                for i in range(start, start + 50):
                    cache.put(i, i * 10)
            except Exception as e:
                errors.append(e)

        def reader(start):
            try:
                for i in range(start, start + 50):
                    cache.get(i)
            except Exception as e:
                errors.append(e)

        threads = []
        for i in range(4):
            threads.append(threading.Thread(target=writer, args=(i * 50,)))
            threads.append(threading.Thread(target=reader, args=(i * 50,)))
        for t in threads:
            t.start()
        for t in threads:
            t.join(timeout=2)

        self.assertEqual(len(errors), 0, f"Errors in threads: {errors}")
        # At least some puts should have succeeded (at most capacity evicts)
        self.assertLessEqual(cache.size(), 100)


if __name__ == "__main__":
    unittest.main()
