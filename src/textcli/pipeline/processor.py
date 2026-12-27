"""Класс-конвейер: применяет список преобразователей к тексту последовательно."""

from typing import Callable, Iterator, Iterable, List
import logging
logger = logging.getLogger("textcli")


class TextProcessor:
    """Получает список преобразователей и применяет их к тексту по порядку."""

    def __init__(self, transformers: Iterable[Callable[[str], str]]):
        self._transformers: List[Callable[[str], str]] = list(transformers)

    def process(self, text: str, verbose: bool = False) -> str:
        """Применяет все преобразователи; при verbose печатает промежуточные шаги."""
        current = text
        for transformer in self._transformers:
            current = transformer(current)
            if verbose:
                logger.debug(f"Преобразователь: {transformer.__name__}")
                logger.debug(f"Промежуточный результат: {current}")
        return current

    def __len__(self) -> int:
        return len(self._transformers)

    def __iter__(self) -> Iterator[Callable[[str], str]]:
        return iter(self._transformers)
