"""Дымовые тесты класса-конвейера."""

import unittest

from src.textcli.pipeline import TextProcessor
from src.textcli.factories import create_replacer, create_word_filter


class TestTextProcessor(unittest.TestCase):
    def test_process_applies_all(self):
        processor = TextProcessor([create_replacer("кот", "пёс"),
                                   create_word_filter(3)])
        self.assertEqual(processor.process("кот спит"), "пёс спит")

    def test_len(self):
        processor = TextProcessor([create_replacer("а", "б"),
                                   create_word_filter(2)])
        self.assertEqual(len(processor), 2)

    def test_iter_gives_functions(self):
        processor = TextProcessor([create_replacer("а", "б")])
        names = [t.__name__ for t in processor]
        self.assertEqual(names, ["replace_text"])

    def test_empty_processor(self):
        processor = TextProcessor([])
        self.assertEqual(processor.process("текст"), "текст")


if __name__ == "__main__":
    unittest.main()
