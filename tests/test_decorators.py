"""Дымовые тесты декораторов."""

import unittest

from src.textcli.decorators import log_calls, count_calls, retry


class TestCountCalls(unittest.TestCase):
    def test_counts_calls(self):
        @count_calls
        def greet(name):
            return f"Привет, {name}!"

        greet("Мир")
        greet("Python")
        self.assertEqual(greet.call_count, 2)

    def test_keeps_name(self):
        @count_calls
        def sample():
            return 1

        self.assertEqual(sample.__name__, "sample")


class TestRetry(unittest.TestCase):
    def test_succeeds_after_failures(self):
        attempts = 0

        @retry(times=3)
        def unstable():
            nonlocal attempts
            attempts += 1
            if attempts < 3:
                raise ValueError("Ошибка выполнения")
            return "Успешно!"

        self.assertEqual(unstable(), "Успешно!")

    def test_raises_after_all_attempts(self):
        @retry(times=2)
        def always_fails():
            raise ValueError("Ошибка")

        with self.assertRaises(ValueError):
            always_fails()


class TestLogCalls(unittest.TestCase):
    def test_returns_result(self):
        @log_calls
        def add(a, b):
            return a + b

        self.assertEqual(add(3, 5), 8)

    def test_keeps_name(self):
        @log_calls
        def my_func():
            return None

        self.assertEqual(my_func.__name__, "my_func")


if __name__ == "__main__":
    unittest.main()
