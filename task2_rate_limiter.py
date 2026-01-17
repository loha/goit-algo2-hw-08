import random
from typing import Dict
import time
from collections import deque


class SlidingWindowRateLimiter:
    def __init__(self, window_size: int = 10, max_requests: int = 1):
        """
        Initialize the rate limiter.
        
        Args:
            window_size: Time window in seconds
            max_requests: Maximum number of requests allowed in the window
        """
        self.window_size = window_size
        self.max_requests = max_requests
        # Store deques of timestamps for each user
        self.user_windows: Dict[str, deque] = {}
    
    def _cleanup_window(self, user_id: str, current_time: float) -> None:
        """
        Clean up outdated requests from the window.
        
        Args:
            user_id: User identifier
            current_time: Current timestamp
        """
        if user_id not in self.user_windows:
            return
        
        window = self.user_windows[user_id]
        
        # Remove timestamps older than window_size
        while window and current_time - window[0] >= self.window_size:
            window.popleft()
        
        # If window is empty, remove user from dictionary
        if not window:
            del self.user_windows[user_id]
    
    def can_send_message(self, user_id: str) -> bool:
        """
        Check if a message can be sent in the current time window.
        
        Args:
            user_id: User identifier
            
        Returns:
            True if message can be sent, False otherwise
        """
        current_time = time.time()
        self._cleanup_window(user_id, current_time)
        
        # If user not in windows or window not full, can send
        if user_id not in self.user_windows:
            return True
        
        return len(self.user_windows[user_id]) < self.max_requests
    
    def record_message(self, user_id: str) -> bool:
        """
        Record a new message and update the user's history.
        
        Args:
            user_id: User identifier
            
        Returns:
            True if message was recorded (allowed), False otherwise
        """
        current_time = time.time()
        self._cleanup_window(user_id, current_time)
        
        # Check if can send
        if user_id not in self.user_windows:
            self.user_windows[user_id] = deque()
        
        if len(self.user_windows[user_id]) < self.max_requests:
            # Record the message
            self.user_windows[user_id].append(current_time)
            return True
        
        return False
    
    def time_until_next_allowed(self, user_id: str) -> float:
        """
        Calculate the waiting time until the next message can be sent.
        
        Args:
            user_id: User identifier
            
        Returns:
            Waiting time in seconds (0 if can send now)
        """
        current_time = time.time()
        self._cleanup_window(user_id, current_time)
        
        # If user not in windows or window not full, can send now
        if user_id not in self.user_windows or len(self.user_windows[user_id]) < self.max_requests:
            return 0.0
        
        # Calculate time until oldest message expires
        oldest_timestamp = self.user_windows[user_id][0]
        time_until_allowed = self.window_size - (current_time - oldest_timestamp)
        
        return max(0.0, time_until_allowed)


# Демонстрація роботи
def test_rate_limiter():
    # Створюємо rate limiter: вікно 10 секунд, 1 повідомлення
    limiter = SlidingWindowRateLimiter(window_size=10, max_requests=1)

    # Симулюємо потік повідомлень від користувачів (послідовні ID від 1 до 20)
    print("\n=== Симуляція потоку повідомлень ===")
    for message_id in range(1, 11):
        # Симулюємо різних користувачів (ID від 1 до 5)
        user_id = message_id % 5 + 1

        result = limiter.record_message(str(user_id))
        wait_time = limiter.time_until_next_allowed(str(user_id))

        print(f"Повідомлення {message_id:2d} | Користувач {user_id} | "
              f"{'✓' if result else f'× (очікування {wait_time:.1f}с)'}")

        # Невелика затримка між повідомленнями для реалістичності
        # Випадкова затримка від 0.1 до 1 секунди
        time.sleep(random.uniform(0.1, 1.0))

    # Чекаємо, поки вікно очиститься
    print("\nОчікуємо 4 секунди...")
    time.sleep(4)

    print("\n=== Нова серія повідомлень після очікування ===")
    for message_id in range(11, 21):
        user_id = message_id % 5 + 1
        result = limiter.record_message(str(user_id))
        wait_time = limiter.time_until_next_allowed(str(user_id))
        print(f"Повідомлення {message_id:2d} | Користувач {user_id} | "
              f"{'✓' if result else f'× (очікування {wait_time:.1f}с)'}")
        # Випадкова затримка від 0.1 до 1 секунди
        time.sleep(random.uniform(0.1, 1.0))


if __name__ == "__main__":
    test_rate_limiter()
