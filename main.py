"""Точка входа CLI-утилиты textcli.

Разбирает аргументы командной строки, читает входной файл,
собирает конвейер из фабрик пакета textcli и записывает результат.
Логика обработки здесь отсутствует — только сборка и вызовы.
"""

import argparse
import sys
import logging
from pathlib import Path
from collections import Counter

from src.textcli import __version__
from src.textcli.analyzers import TextAnalyzer
from src.textcli.factories import (
    create_prefix_adder,
    create_replacer,
    create_word_filter,
)
from src.textcli.pipeline import TextProcessor


def parse_args() -> argparse.Namespace:
    """Разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        prog="textcli",
        description="CLI-утилита для обработки текста (ЛР 10, вариант Closure_1)",
    )
    parser.add_argument(
        "-i", "--input", required=True,
        help="путь к входному файлу (.txt)",
    )
    parser.add_argument(
        "-o", "--output", default="data/output.txt",
        help="путь к выходному файлу (по умолчанию data/output.txt)",
    )
    parser.add_argument(
        "-m", "--mode", choices=["process", "analyze", "stats"],
        default="process",
        help="режим работы: process — конвейер, analyze — анализатор, stats — статистика",
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true",
        help="подробный вывод промежуточных шагов обработки",
    )
    parser.add_argument(
        "--version", action="version", version=f"textcli {__version__}",
        help="показать версию и выйти",
    )
    parser.add_argument(
        "--replace", nargs=2, metavar=("OLD", "NEW"),
        help="заменить все вхождения OLD на NEW",
    )
    parser.add_argument(
        "--prefix",
        help="добавить префикс к каждой строке текста",
    )
    parser.add_argument(
        "--min-length", type=int,
        help="оставить только слова длиной не меньше указанной",
    )
    return parser.parse_args()


def build_transforms(args: argparse.Namespace) -> list:
    """Собирает список преобразователей из заданных аргументов."""
    transforms = []
    if args.replace is not None:
        transforms.append(create_replacer(args.replace[0], args.replace[1]))
    if args.prefix is not None:
        transforms.append(create_prefix_adder(args.prefix))
    if args.min_length is not None:
        transforms.append(create_word_filter(args.min_length))
    return transforms


LOG_PATH = Path("data") / "app.log"


def setup_logger() -> logging.Logger:
    """Настраивает журнал работы в data/app.log."""
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("textcli")
    if not logger.handlers:
        handler = logging.FileHandler(LOG_PATH, encoding="utf-8")
        handler.setFormatter(
            logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
        )
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger


def load_text(path: Path) -> str | None:
    """Читает текст из файла в кодировке utf-8.

    Возвращает None, если файл не читается в UTF-8 (битый формат).
    Предупреждает, если файл пустой.
    """
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = file.read()
    except UnicodeDecodeError:
        print(f"Ошибка: файл не читается в UTF-8 (неверный формат): {path}")
        logging.getLogger("textcli").error("Файл не читается в UTF-8: %s", path)
        return None

    if not data.strip():
        print(f"Предупреждение: файл пустой: {path}")
        logging.getLogger("textcli").warning("Файл пустой: %s", path)

    return data


def save_text(path: Path, text: str) -> None:
    """Записывает текст в файл в кодировке utf-8, создавая папку при необходимости."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        file.write(text)


def mode_process(data: str, args: argparse.Namespace) -> str:
    """Прогоняет текст через конвейер преобразователей."""
    transforms = build_transforms(args)
    if not transforms:
        print("Фильтры не заданы — возвращаю исходные данные без изменений")
        return data
    processor = TextProcessor(transforms)
    return processor.process(data, verbose=args.verbose)


def mode_analyze(data: str, args: argparse.Namespace) -> str:
    """Применяет преобразователи через класс-анализатор, показывает историю."""
    analyzer = TextAnalyzer(data)
    for transformer in build_transforms(args):
        analyzer(transformer)
    print(f"История операций: {analyzer.history()}")
    print(f"Размер текста: {len(analyzer)} символов")
    if args.verbose:
        print(f"Полный текст: {analyzer.data}")
    return analyzer.data


def mode_stats(data: str, args: argparse.Namespace) -> str:
    """Выводит сводную статистику по тексту."""
    words = data.split()
    lines = [line for line in data.split("\n") if line.strip()]
    unique = set(word.lower() for word in words)
    counter = Counter(word.lower() for word in words)
    longest = max(words, key=len) if words else ""
    print(f"Символов: {len(data)}")
    print(f"Слов: {len(words)}")
    print(f"Непустых строк: {len(lines)}")
    print(f"Уникальных слов: {len(unique)}")
    print(f"Три самых частых слова: {counter.most_common(3)}")
    print(f"Самое длинное слово: {longest}")
    return data


def main() -> int:
    """Связывает разбор аргументов, обработку и запись. Возвращает код выхода."""
    args = parse_args()
    logger = setup_logger()
    input_path = Path(args.input)
    output_path = Path(args.output)
    logger.info("Запуск: режим=%s, вход=%s, выход=%s", args.mode, input_path, output_path)

    if input_path.is_dir():
        print(f"Ошибка: это папка, а не файл: {input_path}")
        logger.error("Указана папка вместо файла: %s", input_path)
        return 1

    try:
        data = load_text(input_path)
    except FileNotFoundError:
        print(f"Ошибка: файл не найден: {input_path}")
        logger.error("Файл не найден: %s", input_path)
        return 1
    except IsADirectoryError:
        print(f"Ошибка: это папка, а не файл: {input_path}")
        logger.error("Указана папка вместо файла: %s", input_path)
        return 1
    except PermissionError:
        print(f"Ошибка: нет прав на чтение файла: {input_path}")
        logger.error("Нет прав на чтение: %s", input_path)
        return 1
    except OSError as error:
        print(f"Ошибка при чтении файла: {error}")
        logger.error("Ошибка чтения: %s", error)
        return 1

    if data is None:
        return 3

    if args.mode == "process":
        result = mode_process(data, args)
    elif args.mode == "analyze":
        result = mode_analyze(data, args)
    else:
        result = mode_stats(data, args)

    try:
        save_text(output_path, result)
    except PermissionError:
        print(f"Ошибка: нет прав на запись: {output_path}")
        logger.error("Нет прав на запись: %s", output_path)
        return 2
    except OSError as error:
        print(f"Ошибка при записи файла: {error}")
        logger.error("Ошибка записи: %s", error)
        return 2

    logger.info("Успешно: результат записан в %s", output_path)
    print(f"Результат записан в {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
