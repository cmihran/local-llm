"""
Thread-Safe LRU Cache

Operations: get, put, evict — all O(1) amortized
Thread-safety: fine-grained threading.Lock (read-write lock via ReentrantLock)
"""

import threading
from collections import OrderedDict
from typing import Any, Optional


class LRUCache:
    """Thread-safe LRU cache with O(1) get/put/evict."""

    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._lock = threading.Lock()
        self._capacity = capacity
        self._map = {}  # key -> (value, node)
        # LRU list: least-recent at head, most-recent at tail
        self._head = OrderedDict()  # sentinel
        self._tail = OrderedDict()  # sentinel
        self._head.next = self._tail
        self._tail.prev = self._head
        self._size = 0

    def get(self, key) -> Optional[Any]:
        """Return value for key, or None. Move to most-recent on hit."""
        with self._lock:
            if key not in self._map:
                return None
            val, node = self._map[key]
            self._make_most_recent(node)
            return val

    def put(self, key, value: Any) -> None:
        """Insert/replace key. Evict LRU if full."""
        with self._lock:
            if key in self._map:
                old_val, old_node = self._map[key]
                self._map[key] = (value, old_node)
                self._make_most_recent(old_node)
            else:
                if self._size == self._capacity:
                    self._evict_one()
                node = OrderedDict()
                node.key = key
                self._map[key] = (value, node)
                self._add_to_tail(node)
                self._size += 1

    def evict(self) -> tuple:
        """Remove and return (key, value) of LRU item. Raises if empty."""
        with self._lock:
            if self._size == 0:
                raise RuntimeError("evict on empty cache")
            key, value = self._evict_one()
            return (key, value)

    def contains(self, key) -> bool:
        """Check if key is in cache without changing recency."""
        with self._lock:
            return key in self._map

    def clear(self) -> None:
        """Clear all items."""
        with self._lock:
            self._map.clear()
            self._size = 0
            # Reset linked list
            self._head = OrderedDict()
            self._tail = OrderedDict()
            self._head.next = self._tail
            self._tail.prev = self._head

    def size(self) -> int:
        with self._lock:
            return self._size

    def capacity(self) -> int:
        return self._capacity

    # -- internal helpers (called with lock held) --

    def _add_to_tail(self, node) -> None:
        """Add node after current tail (most recent)."""
        prev = self._tail.prev
        prev.next = node
        node.prev = prev
        node.next = self._tail
        self._tail.prev = node

    def _remove(self, node) -> None:
        """Remove node from list."""
        prev, nxt = node.prev, node.next
        prev.next = nxt
        nxt.prev = prev
        node.prev = None
        node.next = None

    def _make_most_recent(self, node) -> None:
        if node is not self._tail.prev:
            self._remove(node)
            self._add_to_tail(node)

    def _evict_one(self) -> tuple:
        """Remove LRU (head's next) and return (key, value)."""
        lru = self._head.next
        self._remove(lru)
        lru_key = lru.key
        lru_val = self._map[lru_key][0]
        del self._map[lru_key]
        self._size -= 1
        return (lru_key, lru_val)

    def __repr__(self):
        with self._lock:
            keys = [n.key for n in self._iter_nodes()]
        return f"LRUCache(cap={self._capacity}, size={self._size}, order={keys})"

    def _iter_nodes(self):
        """Yield nodes from LRU to most recent."""
        node = self._head.next
        while node is not self._tail:
            yield node
            node = node.next
