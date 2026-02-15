"""
Decorators and closures for error handling and logging.
"""

import time
from functools import wraps


def handle_db_errors(func):
    """
    Decorator to catch and print exceptions gracefully.
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            print(f"System Error: {e}")
            return None
    return wrapper


def log_time(func):
    """
    Decorator to log the execution time of a command.
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"[Time: {end_time - start_time:.4f}s]")
        return result
    return wrapper


def confirm_action(prompt_text):
    """
    Decorator to ask for user confirmation before execution.
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            response = input(f"{prompt_text} (y/n): ").strip().lower()
            if response == 'y':
                return func(*args, **kwargs)
            print("Action cancelled.")
            return None
        return wrapper
    return decorator