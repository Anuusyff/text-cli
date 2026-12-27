"""Декораторы для функций: логирование вызовов, счётчик вызовов, повтор попыток."""

import functools
from typing import Any, Callable
import logging
logger = logging.getLogger("textcli")


def log_calls(func: Callable) -> Callable:
    """Выводит имя функции, переданные аргументы и результат её работы."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logger.debug(f"Вызов функции: {func.__name__}")
        logger.debug(f"Аргументы: {args}, {kwargs}")
        result = func(*args, **kwargs)
        logger.debug(f"Результат: {result}")
        return result
    return wrapper


def count_calls(func: Callable) -> Callable:
    """Считает, сколько раз была вызвана декорированная функция."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def retry(times: int = 3) -> Callable:
    """Повторяет запуск функции до times попыток; при неудаче всех попыток
    пробрасывает последнюю ошибку."""
    if times < 1:
        raise ValueError("Количество попыток должно быть не меньше 1")

    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_error = None
            for _ in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_error = e
            raise last_error
        return wrapper
    return decorator
