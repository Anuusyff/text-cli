"""Дымовые тесты фабрик-замыканий."""

import unittest

from src.textcli.factories import (
    create_replacer,
    create_prefix_adder,
    create_word_filter,
    create_pipeline,
)


class TestReplacer(unittest.TestCase):
    def test_replaces_word(self):
        f = create_replacer("кот", "пёс")
        self.assertEqual(f("У меня есть кот"), "У меня есть пёс")

    def test_no_match(self):
        f = create_replacer("кот", "пёс")
        self.assertEqual(f("собака"), "собака")


class TestPrefixAdder(unittest.TestCase):
    def test_adds_prefix_to_each_line(self):
        f = create_prefix_adder(">> ")
        self.assertEqual(f("первая\nвторая"), ">> первая\n>> вторая")

    def test_empty_text(self):
        f = create_prefix_adder(">> ")
        self.assertEqual(f(""), ">> ")


class TestWordFilter(unittest.TestCase):
    def test_filters_short_words(self):
        f = create_word_filter(3)
        self.assertEqual(f("я иду в большой лес"), "иду большой лес")

    def test_empty_input(self):
        self.assertEqual(create_word_filter(3)(""), "")


class TestPipeline(unittest.TestCase):
    def test_applies_in_order(self):
        pipeline = create_pipeline([create_replacer("кот", "пёс"),
                                    create_prefix_adder("> ")])
        self.assertEqual(pipeline("кот"), "> пёс")

    def test_empty_pipeline(self):
        self.assertEqual(create_pipeline([])("текст"), "текст")


if __name__ == "__main__":
    unittest.main()
