"""Thread-safe O(1) LRU cache.

Design:
  - dict[key] -> node for O(1) lookup
  - doubly-linked list for O(1) recency moves and eviction
  - one lock guards both structures, so invariants always hold

Locking trade-offs
------------------
1. Global lock (this default): simplest, strictly correct LRU ordering,
   but every op (even unrelated keys) is serialized. Contention grows
   with core count; throughput plateaus once lock acquisition dominates.
2. Segmented / striped lock: N buckets, each with its own LRU + lock.
   Removes cross-bucket contention and scales near-linearly, but:
     - Eviction is per-segment, so the *global* "least recently used"
       is only approximate (a popular key in a hot segment vs a cold
       one). Effective capacity per segment is capacity/N.
     - More code paths to get right (segment growth, migration if
       rebalancing).
   Good for throughput, acceptable when approximate LRU is fine
   (e.g. memoization, HTTP caches).
3. RWLock: read-mostly workloads can share reads. Python threads share
   the GIL, so the gain is small compared to C++; adds complexity
   (writer starvation, upgrade hazards). Rarely worth it here.
4. Lock-free (CAS on linked list): no shared lock at all, but removal
   of a node requires reader synchronization / hazard pointers; much
   harder to get right and rarely beats a well-placed lock in Python
   because the GIL already serializes bytecode execution.
"""

from __future__ import annotations

from collections.abc import Iterator
from threading import RLock
from typing import Any, Hashable, Optional


class _Node:
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key: Hashable, value: Any) -> None:
        self.key = key
        self.value = value
        self.prev: Optional["_Node"] = None
        self.next: Optional["_Node"] = None


class LRUCache:
    """Thread-safe LRU cache with O(1) get/put/amortized-evict."""

    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._capacity = capacity
        self._lock = RLock()
        self._map: dict[Hashable, _Node] = {}
        # sentinel head (most recent) and tail (least recent)
        self._head = _Node(None, None)
        self._tail = _Node(None, None)
        self._head.next = self._tail
        self._tail.prev = self._head
        self._evictions = 0
        self._hits = 0
        self._misses = 0

    # --- list helpers (caller must hold the lock) ----------------------

    def _unlink(self, node: _Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

    def _push_front(self, node: _Node) -> None:
        node.prev = self._head
        node.next = self._head.next
        self._head.next.prev = node
        self._head.next = node

    # --- public API -----------------------------------------------------

    @property
    def capacity(self) -> int:
        return self._capacity

    @property
    def size(self) -> int:
        with self._lock:
            return len(self._map)

    @property
    def evictions(self) -> int:
        with self._lock:
            return self._evictions

    @property
    def stats(self) -> dict:
        with self._lock:
            total = self._hits + self._misses
            rate = self._hits / total if total else 0.0
            return {
                "size": len(self._map),
                "hits": self._hits,
                "misses": self._misses,
                "hit_rate": rate,
                "evictions": self._evictions,
            }

    def get(self, key: Hashable, default: Any = None) -> Any:
        """O(1). Returns value, marks key most-recent; default if absent."""
        with self._lock:
            node = self._map.get(key)
            if node is None:
                self._misses += 1
                return default
            self._hits += 1
            self._unlink(node)
            self._push_front(node)
            return node.value

    def put(self, key: Hashable, value: Any) -> None:
        """O(1) amortized: inserts/moves, evicts LRU if over capacity."""
        with self._lock:
            node = self._map.get(key)
            if node is not None:
                node.value = value
                self._unlink(node)
                self._push_front(node)
                return
            node = _Node(key, value)
            self._map[key] = node
            self._push_front(node)
            if len(self._map) > self._capacity:
                lru = self._tail.prev
                self._unlink(lru)
                del self._map[lru.key]
                self._evictions += 1

    def delete(self, key: Hashable) -> bool:
        with self._lock:
            node = self._map.pop(key, None)
            if node is None:
                return False
            self._unlink(node)
            return True

    def clear(self) -> None:
        with self._lock:
            self._map.clear()
            self._evictions = 0
            self._head.next = self._tail
            self._tail.prev = self._head

    def contains(self, key: Hashable) -> bool:
        """Like `in` without affecting recency."""
        with self._lock:
            return key in self._map

    def __contains__(self, key: Hashable) -> bool:
        return self.contains(key)

    def __len__(self) -> int:
        return self.size

    def items(self) -> Iterator[tuple[Hashable, Any]]:
        """Snapshot of entries, most-recent first (consistent under lock)."""
        with self._lock:
            out = []
            cur = self._head.next
            while cur is not self._tail:
                out.append((cur.key, cur.value))
                cur = cur.next
        return iter(out)
