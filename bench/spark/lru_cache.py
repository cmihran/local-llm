"""Thread-safe LRU Cache with O(1) amortized get/put/evict.

Design:
  - Hash map: key -> node, for O(1) lookup.
  - Doubly linked list (with head/tail sentinels) for O(1) recency ordering:
    MRU at head.next, LRU at tail.prev.
  - On get: move node to front. On put: insert/update + move to front,
    evict tail.prev while len > capacity.
  - All public mutating/reading ops take a single RLock (coarse-grained).

Locking trade-offs (see docstring of ThreadSafeLRUCache for summary):
  1. Coarse-grained RLock (chosen): simple, correct, O(1) ops stay fast in
     CPython due to GIL; contention serializes all ops.
  2. RWLock: allows concurrent gets, but gets mutate recency list, so they
     are writes anyway -> no benefit unless recency update is skipped/sampled.
  3. Fine-grained / striped locks: higher complexity, lock-ordering deadlock
     risk, only pays off for sharded caches with independent partitions.
  4. Lock-free: very hard in Python (GIL + GC); OrderedDict + atomic ops still
     need a lock for compound move-to-front + evict sequences.
"""

from __future__ import annotations

import threading
from typing import Generic, Hashable, Optional, TypeVar

K = TypeVar("K", bound=Hashable)
V = TypeVar("V")


class _Node(Generic[K, V]):
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key: K, value: V):
        self.key = key
        self.value = value
        self.prev: Optional[_Node[K, V]] = None
        self.next: Optional[_Node[K, V]] = None


class ThreadSafeLRUCache(Generic[K, V]):
    """Fixed-capacity LRU cache safe for use from multiple threads.

    Locking trade-offs:
      - We use one ``threading.RLock`` guarding map + list together. This keeps
        the compound operations (lookup + unlink + relink + maybe evict)
        atomic, which is required for correctness: without a lock, two threads
        could interleave pointer updates and corrupt the list, or both evict
        different victims and exceed capacity.
      - Why not a read/write lock? ``get`` looks like a read but mutates the
        recency list (move-to-front), so it needs exclusive access anyway.
        An RWLock only helps if you accept stale recency (e.g. only update on
        a sample of hits, or use CLOCK/2Q approximations).
      - Why not fine-grained per-node locks? Move-to-front touches up to 5
        pointers across 3 nodes + the dict. You would need ordered acquisition
        to avoid deadlock (hand-over-hand locking), which adds overhead that
        dwarfs the O(1) pointer work. Only worthwhile with sharding
        (N independent LRU segments, each with its own lock, key hashed to a
        segment) at the cost of globally-inexact LRU.
      - CPython GIL note: the GIL does NOT make compound ops atomic. Bytecode
        can switch threads between dict lookup and list splicing. You still
        need the lock. The lock is cheap/uncontended in most workloads; under
        heavy contention, shard or use an approximate policy.
      - RLock (reentrant) vs Lock: RLock lets us compose public methods
        (e.g. ``__len__`` inside ``put`` paths, callbacks) without self-deadlock,
        at a tiny extra cost. Callbacks/user code must never be invoked while
        holding the lock (we don't) to avoid inversion.
    """

    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("capacity must be > 0")
        self.capacity = capacity
        self._map: dict[K, _Node[K, V]] = {}
        # Sentinel head (MRU side) and tail (LRU side).
        self._head: _Node[K, V] = _Node(None, None)  # type: ignore[arg-type]
        self._tail: _Node[K, V] = _Node(None, None)  # type: ignore[arg-type]
        self._head.next = self._tail
        self._tail.prev = self._head
        self._lock = threading.RLock()

    # -- internal helpers (must be called with lock held) --
    def _add_to_front(self, node: _Node[K, V]) -> None:
        node.prev = self._head
        node.next = self._head.next
        assert self._head.next is not None
        self._head.next.prev = node
        self._head.next = node

    def _remove(self, node: _Node[K, V]) -> None:
        assert node.prev is not None and node.next is not None
        node.prev.next = node.next
        node.next.prev = node.prev
        node.prev = node.next = None

    def _move_to_front(self, node: _Node[K, V]) -> None:
        self._remove(node)
        self._add_to_front(node)

    # -- public API: all O(1) amortized --
    def get(self, key: K, default: Optional[V] = None) -> Optional[V]:
        """Return value for key and mark as MRU, else default. O(1)."""
        with self._lock:
            node = self._map.get(key)
            if node is None:
                return default
            self._move_to_front(node)
            return node.value

    def __getitem__(self, key: K) -> V:
        with self._lock:
            node = self._map.get(key)
            if node is None:
                raise KeyError(key)
            self._move_to_front(node)
            return node.value

    def __setitem__(self, key: K, value: V) -> None:
        self.put(key, value)

    def put(self, key: K, value: V) -> Optional[K]:
        """Insert/update key. Returns evicted key if capacity was exceeded, else None. O(1)."""
        with self._lock:
            node = self._map.get(key)
            if node is not None:
                node.value = value
                self._move_to_front(node)
                return None
            node = _Node(key, value)
            self._map[key] = node
            self._add_to_front(node)
            if len(self._map) > self.capacity:
                lru = self._tail.prev
                assert lru is not None and lru is not self._head
                self._remove(lru)
                del self._map[lru.key]
                return lru.key
            return None

    def evict(self, key: Optional[K] = None) -> Optional[K]:
        """Remove a key, or the LRU key if key is None. Returns removed key or None. O(1).

        Named 'evict' per spec; doubles as explicit delete + pop-LRU.
        """
        with self._lock:
            if not self._map:
                return None
            if key is None:
                lru = self._tail.prev
                assert lru is not None and lru is not self._head
                key = lru.key
            node = self._map.pop(key, None)
            if node is None:
                return None
            self._remove(node)
            return key

    # alias for dict-like familiarity
    delete = evict

    def __contains__(self, key: object) -> bool:
        with self._lock:
            return key in self._map

    def __len__(self) -> int:
        with self._lock:
            return len(self._map)

    def clear(self) -> None:
        with self._lock:
            self._map.clear()
            self._head.next = self._tail
            self._tail.prev = self._head

    def keys_mru_to_lru(self) -> list[K]:
        """Snapshot keys from most- to least-recently-used (for testing/debug). O(n)."""
        with self._lock:
            out: list[K] = []
            cur = self._head.next
            while cur is not None and cur is not self._tail:
                out.append(cur.key)
                cur = cur.next
            return out
