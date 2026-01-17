"""
Main file for running homework tasks.

Task 1: LRU Cache optimization for range sum queries
Task 2: Sliding Window Rate Limiter for chat messages
"""

import sys


def main():
    print("=" * 60)
    print("Homework 08 - Algorithms")
    print("=" * 60)
    print("\nAvailable tasks:")
    print("1. Task 1: LRU Cache Optimization")
    print("2. Task 2: Rate Limiter (Sliding Window)")
    print("3. Run both tasks")
    print("=" * 60)
    
    choice = input("\nEnter task number (1, 2, or 3): ").strip()
    
    if choice == "1":
        print("\n" + "=" * 60)
        print("Running Task 1: LRU Cache Optimization")
        print("=" * 60)
        from task1_lru_cache import main as task1_main
        task1_main()
    elif choice == "2":
        print("\n" + "=" * 60)
        print("Running Task 2: Rate Limiter (Sliding Window)")
        print("=" * 60)
        from task2_rate_limiter import test_rate_limiter
        test_rate_limiter()
    elif choice == "3":
        print("\n" + "=" * 60)
        print("Running Task 1: LRU Cache Optimization")
        print("=" * 60)
        from task1_lru_cache import main as task1_main
        task1_main()
        
        print("\n\n" + "=" * 60)
        print("Running Task 2: Rate Limiter (Sliding Window)")
        print("=" * 60)
        from task2_rate_limiter import test_rate_limiter
        test_rate_limiter()
    else:
        print("Invalid choice. Please run again and select 1, 2, or 3.")
        sys.exit(1)


if __name__ == "__main__":
    main()
