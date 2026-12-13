"""Класс-анализатор текста: применяет преобразователи и хранит историю операций."""

from typing import Callable, List


class TextAnalyzer:
    """Хранит текст, применяет к нему преобразователи и сохраняет историю."""

    def __init__(self, text: str):
        self._data = text
        self._history: List[str] = []

    def __call__(self, transformer: Callable[[str], str]) -> "TextAnalyzer":
        self._data = transformer(self._data)
        self._history.append(transformer.__name__)
        return self

    def __len__(self) -> int:
        return len(self._data)

    def __str__(self) -> str:
        return self._data[:50]

    def history(self) -> List[str]:
        """Возвращает копию истории применённых преобразователей."""
        return self._history.copy()

    @property
    def data(self) -> str:
        """Текущее состояние текста."""
        return self._data
