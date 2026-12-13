"""Дымовые тесты класса-анализатора."""

import unittest

from src.textcli.analyzers import TextAnalyzer
from src.textcli.factories import create_replacer, create_prefix_adder


class TestTextAnalyzer(unittest.TestCase):
    def test_call_applies_transformer(self):
        analyzer = TextAnalyzer("кот")
        analyzer(create_replacer("кот", "пёс"))
        self.assertEqual(analyzer.data, "пёс")

    def test_history(self):
        analyzer = TextAnalyzer("кот")
        analyzer(create_replacer("кот", "пёс"))
        analyzer(create_prefix_adder("Т: "))
        self.assertEqual(analyzer.history(), ["replace_text", "add_prefix"])

    def test_len_returns_text_length(self):
        analyzer = TextAnalyzer("кот")
        self.assertEqual(len(analyzer), 3)

    def test_str_returns_first_50_chars(self):
        analyzer = TextAnalyzer("а" * 60)
        self.assertEqual(str(analyzer), "а" * 50)


if __name__ == "__main__":
    unittest.main()
