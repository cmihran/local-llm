import threading
import unittest

from lru_cache import ThreadSafeLRUCache


class TestLRU(unittest.TestCase):
    def test_basic_put_get(self):
        c = ThreadSafeLRUCache(2)
        c.put("a", 1)
        self.assertEqual(c.get("a"), 1)
        self.assertIsNone(c.get("missing"))

    def test_lru_eviction_order(self):
        c = ThreadSafeLRUCache(3)
        c.put("a", 1)
        c.put("b", 2)
        c.put("c", 3)
        self.assertEqual(c.keys_mru_to_lru(), ["c", "b", "a"])
        c.get("a")  # a becomes MRU
        self.assertEqual(c.keys_mru_to_lru(), ["a", "c", "b"])
        evicted = c.put("d", 4)  # evicts b (LRU)
        self.assertEqual(evicted, "b")
        self.assertIsNone(c.get("b"))
        self.assertEqual(c.keys_mru_to_lru(), ["d", "a", "c"])

    def test_update_existing_no_evict(self):
        c = ThreadSafeLRUCache(2)
        c.put("a", 1)
        c.put("b", 2)
        self.assertIsNone(c.put("a", 10))
        self.assertEqual(c.get("a"), 10)
        self.assertEqual(len(c), 2)
        self.assertEqual(c.keys_mru_to_lru(), ["a", "b"])

    def test_explicit_evict(self):
        c = ThreadSafeLRUCache(2)
        c.put("a", 1)
        c.put("b", 2)
        self.assertEqual(c.evict("a"), "a")
        self.assertNotIn("a", c)
        self.assertIsNone(c.evict("nonexistent"))
        self.assertEqual(c.evict(), "b")  # pops LRU (only item)
        self.assertEqual(len(c), 0)
        self.assertIsNone(c.evict())  # empty

    def test_capacity_one(self):
        c = ThreadSafeLRUCache(1)
        c.put("a", 1)
        self.assertEqual(c.put("b", 2), "a")
        self.assertEqual(c.get("b"), 2)
        self.assertIsNone(c.get("a"))

    def test_invalid_capacity(self):
        with self.assertRaises(ValueError):
            ThreadSafeLRUCache(0)

    def test_dict_interface(self):
        c = ThreadSafeLRUCache(2)
        c["x"] = 5
        self.assertEqual(c["x"], 5)
        with self.assertRaises(KeyError):
            _ = c["nope"]
        c.clear()
        self.assertEqual(len(c), 0)

    def test_concurrent_no_corruption(self):
        # N threads hammer disjoint + overlapping keys; then verify invariants:
        # size <= capacity, list length matches map size, no cycles.
        cap = 50
        c: ThreadSafeLRUCache[int, int] = ThreadSafeLRUCache(cap)
        errors: list = []

        def worker(base: int):
            try:
                for i in range(2000):
                    k = (base + i) % 100
                    c.put(k, i)
                    c.get(k)
                    c.get(k + 1000)  # mostly misses
                    if i % 7 == 0:
                        c.evict(k)
            except Exception as e:  # noqa: BLE001
                errors.append(e)

        threads = [threading.Thread(target=worker, args=(t * 13,)) for t in range(8)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()

        self.assertEqual(errors, [])
        self.assertLessEqual(len(c), cap)
        keys = c.keys_mru_to_lru()
        self.assertEqual(len(keys), len(c))  # list consistent with map
        self.assertEqual(len(set(keys)), len(keys))  # no duplicates/cycles

    def test_concurrent_same_key(self):
        c: ThreadSafeLRUCache[str, int] = ThreadSafeLRUCache(10)
        c.put("k", 0)

        def writer(v: int):
            for _ in range(1000):
                c.put("k", v)

        threads = [threading.Thread(target=writer, args=(v,)) for v in range(8)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        self.assertIn(c.get("k"), list(range(8)))
        self.assertLessEqual(len(c), 10)


if __name__ == "__main__":
    unittest.main()
