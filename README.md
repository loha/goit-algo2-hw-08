# Homework 08 - Algorithms

This homework contains two tasks focused on optimization algorithms and rate limiting.

## Task 1: LRU Cache Optimization

Implementation of an LRU (Least Recently Used) cache to optimize range sum queries on large arrays.

### Features:
- **LRU Cache**: Custom implementation with O(1) get and put operations
- **Range Sum Queries**: Calculate sum of array elements in a given range
- **Update Operations**: Modify array elements and invalidate affected cache entries
- **Performance Comparison**: Measures execution time with and without caching

### Key Components:
- `LRUCache`: Doubly linked list-based cache with configurable capacity
- `range_sum_no_cache()`: Calculate range sum without caching
- `range_sum_with_cache()`: Calculate range sum with LRU caching
- `update_no_cache()`: Update array element without cache invalidation
- `update_with_cache()`: Update array element and invalidate affected cache entries

### Test Parameters:
- Array size: 100,000 elements
- Number of queries: 50,000
- Cache capacity: 1,000 entries
- Hot ranges: 30 frequently accessed ranges (95% of queries)
- Update queries: 3% of total queries

### Expected Performance:
The cache should provide 2-3x speedup for this workload due to the high proportion of repeated "hot" queries.

## Task 2: Rate Limiter (Sliding Window)

Implementation of a rate limiter using the Sliding Window algorithm to prevent spam in a chat system.

### Features:
- **Sliding Window Algorithm**: Precise time-based rate limiting
- **Per-User Tracking**: Independent rate limits for each user
- **Automatic Cleanup**: Removes expired timestamps from the window
- **Wait Time Calculation**: Tells users how long until they can send next message

### Key Components:
- `SlidingWindowRateLimiter`: Main rate limiter class
- `_cleanup_window()`: Removes outdated requests from the window
- `can_send_message()`: Checks if a message can be sent
- `record_message()`: Records a new message and updates history
- `time_until_next_allowed()`: Calculates waiting time until next allowed message

### Parameters:
- Window size: 10 seconds
- Max requests per window: 1 message
- Data structure: `collections.deque` for efficient timestamp management

### Behavior:
- First message from any user is always allowed
- Subsequent messages within 10 seconds are blocked
- Users are automatically removed from tracking when their window expires
- Each user has independent rate limiting

## Running the Tasks

### Run Both Tasks:
```bash
python main.py
# Then select option 3
```

### Run Task 1 Only:
```bash
python task1_lru_cache.py
```

### Run Task 2 Only:
```bash
python task2_rate_limiter.py
```

## Expected Output

### Task 1:
```
Generating test data...
Testing with 100000 elements and 50000 queries...

Без кешу :  12.06 c
LRU-кеш  :   4.71 c  (прискорення ×2.6)
```

### Task 2:
```
=== Симуляція потоку повідомлень ===
Повідомлення  1 | Користувач 2 | ✓
Повідомлення  2 | Користувач 3 | ✓
Повідомлення  3 | Користувач 4 | ✓
Повідомлення  4 | Користувач 5 | ✓
Повідомлення  5 | Користувач 1 | ✓
Повідомлення  6 | Користувач 2 | × (очікування 7.0с)
Повідомлення  7 | Користувач 3 | × (очікування 6.5с)
Повідомлення  8 | Користувач 4 | × (очікування 7.0с)
Повідомлення  9 | Користувач 5 | × (очікування 6.8с)
Повідомлення 10 | Користувач 1 | × (очікування 7.4с)

Очікуємо 4 секунди...

=== Нова серія повідомлень після очікування ===
Повідомлення 11 | Користувач 2 | × (очікування 1.0с)
Повідомлення 12 | Користувач 3 | × (очікування 0.7с)
Повідомлення 13 | Користувач 4 | × (очікування 0.4с)
Повідомлення 14 | Користувач 5 | × (очікування 0.0с)
Повідомлення 15 | Користувач 1 | ✓
Повідомлення 16 | Користувач 2 | ✓
Повідомлення 17 | Користувач 3 | ✓
Повідомлення 18 | Користувач 4 | ✓
Повідомлення 19 | Користувач 5 | ✓
Повідомлення 20 | Користувач 1 | × (очікування 7.0с)
```

## Implementation Details

### Task 1 - LRU Cache

The LRU cache uses a combination of:
- **Hash map** (dictionary) for O(1) lookups
- **Doubly linked list** for O(1) reordering of elements

When the cache is full and a new item needs to be added:
1. The least recently used item (at the tail) is removed
2. The new item is added at the head
3. Any accessed item is moved to the head

Cache invalidation on updates:
- When an array element is updated, all cached ranges containing that index are invalidated
- This ensures data consistency at the cost of some cache entries

### Task 2 - Sliding Window Rate Limiter

The sliding window algorithm:
1. Stores timestamps of all requests in the current window
2. On each new request, removes expired timestamps (older than window_size)
3. Checks if the number of remaining timestamps is below the limit
4. If allowed, adds the current timestamp; otherwise, rejects the request

Benefits:
- **Precise control**: Exact time-based limiting (not bucket-based)
- **Memory efficient**: Only stores timestamps within the window
- **Fair**: Uses actual request times, not approximations
- **Per-user isolation**: Each user has independent limits

## Requirements

- Python 3.7+
- Standard library only (no external dependencies)

## Files

- `task1_lru_cache.py` - Task 1 implementation
- `task2_rate_limiter.py` - Task 2 implementation
- `main.py` - Main entry point to run tasks
- `task.txt` - Original task specification
- `README.md` - This file
