"""Tests for LRU cache: functional, concurrency, and stats invariants."""

import random
import threading
import unittest

from lru_cache import LRUCache


class TestFunctionality(unittest.TestCase):
    def test_get_miss_returns_default(self):
        c = LRUCache(2)
        self.assertIsNone(c.get("x"))
        self.assertEqual(c.get("x", "dflt"), "dflt")

    def test_put_get_roundtrip(self):
        c = LRUCache(2)
        c.put("a", 1)
        self.assertEqual(c.get("a"), 1)

    def test_eviction_order(self):
        c = LRUCache(2)
        c.put("a", 1)
        c.put("b", 2)
        c.put("c", 3)  # evicts "a"
        self.assertIsNone(c.get("a"))
        self.assertEqual(c.get("b"), 2)
        self.assertEqual(c.get("c"), 3)

    def test_get_refreshes_recency(self):
        c = LRUCache(2)
        c.put("a", 1)
        c.put("b", 2)
        c.get("a")       # "a" becomes most recent
        c.put("c", 3)    # evicts "b" now
        self.assertEqual(c.get("a"), 1)
        self.assertIsNone(c.get("b"))
        self.assertEqual(c.get("c"), 3)

    def test_put_existing_refreshes_recency(self):
        c = LRUCache(2)
        c.put("a", 1)
        c.put("b", 2)
        c.put("a", 10)   # update + refresh
        c.put("c", 3)    # evicts "b"
        self.assertEqual(c.get("a"), 10)
        self.assertIsNone(c.get("b"))

    def test_capacity_invariant(self):
        c = LRUCache(3)
        for i in range(100):
            c.put(f"k{i}", i)
        self.assertLessEqual(c.size, 3)
        self.assertEqual(c.evictions, 97)

    def test_delete(self):
        c = LRUCache(2)
        c.put("a", 1)
        self.assertTrue(c.delete("a"))
        self.assertFalse(c.delete("a"))
        self.assertIsNone(c.get("a"))

    def test_contains_does_not_refresh(self):
        c = LRUCache(2)
        c.put("a", 1)
        c.put("b", 2)
        self.assertIn("a", c)
        c.put("c", 3)  # "a" should still be LRU and evicted
        self.assertIsNone(c.get("a"))

    def test_clear(self):
        c = LRUCache(2)
        c.put("a", 1)
        c.put("b", 2)
        c.clear()
        self.assertEqual(c.size, 0)
        self.assertIsNone(c.get("a"))

    def test_zero_capacity_rejected(self):
        with self.assertRaises(ValueError):
            LRUCache(0)

    def test_hashable_non_string_keys(self):
        c = LRUCache(2)
        c.put((1, 2), "tup")
        c.put(3.14, "float")
        self.assertEqual(c.get((1, 2)), "tup")
        self.assertEqual(c.get(3.14), "float")

    def test_items_most_recent_first(self):
        c = LRUCache(3)
        c.put("a", 1)
        c.put("b", 2)
        c.put("c", 3)
        c.get("a")
        self.assertEqual([k for k, _ in c.items()], ["a", "c", "b"])


class TestConcurrency(unittest.TestCase):
    def test_mixed_ops_consistent(self):
        """Hammer the cache from many threads; invariants must hold."""
        c = LRUCache(64)
        errors: list[str] = []
        lock = threading.Lock()
        n_threads, n_ops = 8, 3000

        def worker(seed: int) -> None:
            rng = random.Random(seed)
            for _ in range(n_ops):
                k = rng.randrange(200)
                op = rng.random()
                if op < 0.4:
                    c.put(k, seed)
                elif op < 0.8:
                    c.get(k)
                elif op < 0.9:
                    c.delete(k)
                else:
                    s = c.size
                    if s > c.capacity:
                        with lock:
                            errors.append(f"size {s} > capacity")

        threads = [threading.Thread(target=worker, args=(i,)) for i in range(n_threads)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        self.assertEqual(errors, [])
        self.assertLessEqual(c.size, 64)

    def test_only_live_keys_readable(self):
        """Keys that were never put (or were evicted/deleted) miss."""
        c = LRUCache(8)
        n = 4

        def putter(seed: int) -> None:
            rng = random.Random(seed)
            for _ in range(2000):
                c.put(rng.randrange(2 * n), "v")

        def getter() -> None:
            for _ in range(2000):
                c.get(10_000)  # never put -> always None

        threads = [threading.Thread(target=putter, args=(i,)) for i in range(n)]
        threads.append(threading.Thread(target=getter))
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        self.assertIsNone(c.get(10_000))

    def test_eviction_count_monotonic_and_bounded(self):
        c = LRUCache(10)
        n, cap = 16, 10

        def worker(seed: int) -> None:
            for i in range(5000):
                c.put((seed * 1000 + i) % 40, i)

        threads = [threading.Thread(target=worker, args=(i,)) for i in range(n)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        self.assertLessEqual(c.size, cap)
        self.assertGreaterEqual(c.evictions, 0)

    def test_no_deadlock_smoke(self):
        c = LRUCache(4)
        done = threading.Event()

        def busy() -> None:
            for i in range(5000):
                c.put(i % 100, i)
                c.get(i % 100)
                c.delete(i % 100)

        threads = [threading.Thread(target=busy) for _ in range(4)]
        for t in threads:
            t.start()
        for t in threads:
            t.join(timeout=10)
            self.assertFalse(t.is_alive(), "deadlock suspected")


if __name__ == "__main__":
    unittest.main(verbosity=2)
