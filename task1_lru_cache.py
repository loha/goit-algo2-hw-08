import random
import time


class LRUCache:
    """LRU Cache implementation using a dictionary and doubly linked list concept."""
    
    class Node:
        def __init__(self, key, value):
            self.key = key
            self.value = value
            self.prev = None
            self.next = None
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.head = self.Node(0, 0)  # Dummy head
        self.tail = self.Node(0, 0)  # Dummy tail
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def _remove(self, node):
        """Remove node from linked list."""
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node
    
    def _add_to_head(self, node):
        """Add node right after head."""
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node
    
    def get(self, key):
        """Get value by key. Returns -1 if not found."""
        if key in self.cache:
            node = self.cache[key]
            self._remove(node)
            self._add_to_head(node)
            return node.value
        return -1
    
    def put(self, key, value):
        """Put key-value pair in cache."""
        if key in self.cache:
            self._remove(self.cache[key])
        
        node = self.Node(key, value)
        self._add_to_head(node)
        self.cache[key] = node
        
        if len(self.cache) > self.capacity:
            # Remove least recently used (tail.prev)
            lru = self.tail.prev
            self._remove(lru)
            del self.cache[lru.key]
    
    def keys(self):
        """Return all keys in cache."""
        return list(self.cache.keys())
    
    def remove(self, key):
        """Remove key from cache."""
        if key in self.cache:
            node = self.cache[key]
            self._remove(node)
            del self.cache[key]


# Global cache for the with_cache functions
cache = LRUCache(capacity=1000)


def range_sum_no_cache(array, left, right):
    """Calculate sum of elements in range [left, right] without caching."""
    return sum(array[left:right + 1])


def update_no_cache(array, index, value):
    """Update element at index without caching."""
    array[index] = value


def range_sum_with_cache(array, left, right):
    """Calculate sum of elements in range [left, right] with LRU caching."""
    key = (left, right)
    
    # Try to get from cache
    cached_value = cache.get(key)
    if cached_value != -1:
        return cached_value
    
    # Cache miss - calculate and store
    result = sum(array[left:right + 1])
    cache.put(key, result)
    return result


def update_with_cache(array, index, value):
    """Update element at index and invalidate affected cache entries."""
    array[index] = value
    
    # Invalidate all cache entries that contain this index
    keys_to_remove = []
    for key in cache.keys():
        left, right = key
        if left <= index <= right:
            keys_to_remove.append(key)
    
    for key in keys_to_remove:
        cache.remove(key)


def make_queries(n, q, hot_pool=30, p_hot=0.95, p_update=0.03):
    """Generate test queries with hot ranges."""
    hot = [(random.randint(0, n//2), random.randint(n//2, n-1))
           for _ in range(hot_pool)]
    queries = []
    for _ in range(q):
        if random.random() < p_update:        # ~3% queries — Update
            idx = random.randint(0, n-1)
            val = random.randint(1, 100)
            queries.append(("Update", idx, val))
        else:                                 # ~97% — Range
            if random.random() < p_hot:       # 95% — "hot" ranges
                left, right = random.choice(hot)
            else:                             # 5% — random ranges
                left = random.randint(0, n-1)
                right = random.randint(left, n-1)
            queries.append(("Range", left, right))
    return queries


def test_without_cache(array, queries):
    """Execute all queries without cache."""
    for query in queries:
        if query[0] == "Update":
            _, idx, val = query
            update_no_cache(array, idx, val)
        else:  # Range
            _, left, right = query
            range_sum_no_cache(array, left, right)


def test_with_cache(array, queries):
    """Execute all queries with cache."""
    for query in queries:
        if query[0] == "Update":
            _, idx, val = query
            update_with_cache(array, idx, val)
        else:  # Range
            _, left, right = query
            range_sum_with_cache(array, left, right)


def main():
    # Parameters
    n = 100_000
    q = 50_000
    
    print("Generating test data...")
    # Create array
    array_no_cache = [random.randint(1, 100) for _ in range(n)]
    array_with_cache = array_no_cache.copy()
    
    # Generate queries
    queries = make_queries(n, q)
    
    print(f"Testing with {n} elements and {q} queries...\n")
    
    # Test without cache
    start_time = time.time()
    test_without_cache(array_no_cache, queries)
    time_no_cache = time.time() - start_time
    
    # Reset cache and test with cache
    global cache
    cache = LRUCache(capacity=1000)
    
    start_time = time.time()
    test_with_cache(array_with_cache, queries)
    time_with_cache = time.time() - start_time
    
    # Display results
    speedup = time_no_cache / time_with_cache if time_with_cache > 0 else 0
    print(f"Без кешу : {time_no_cache:6.2f} c")
    print(f"LRU-кеш  : {time_with_cache:6.2f} c  (прискорення ×{speedup:.1f})")


if __name__ == "__main__":
    main()
