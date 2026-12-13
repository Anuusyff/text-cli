"""Фабрики-замыкания для преобразования и фильтрации текста (Задание 1 ЛР 8)."""

from typing import Callable, List


def create_replacer(old: str, new: str) -> Callable[[str], str]:
    """Возвращает функцию, заменяющую все вхождения old на new в тексте."""
    def replace_text(text: str) -> str:
        return text.replace(old, new)
    return replace_text


def create_prefix_adder(prefix: str) -> Callable[[str], str]:
    """Возвращает функцию, добавляющую prefix к каждой строке текста."""
    def add_prefix(text: str) -> str:
        lines = text.split("\n")
        result = []
        for line in lines:
            result.append(prefix + line)
        return "\n".join(result)
    return add_prefix


def create_word_filter(min_length: int) -> Callable[[str], str]:
    """Возвращает функцию, оставляющую только слова длиной не меньше min_length."""
    def filter_words(text: str) -> str:
        words = text.split()
        result = []
        for word in words:
            if len(word) >= min_length:
                result.append(word)
        return " ".join(result)
    return filter_words


def create_pipeline(funcs: List[Callable[[str], str]]) -> Callable[[str], str]:
    """Возвращает функцию, применяющую все преобразователи по порядку."""
    def pipeline(text: str) -> str:
        result = text
        for func in funcs:
            result = func(result)
        return result
    return pipeline
