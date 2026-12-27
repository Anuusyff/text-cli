# text-cli

CLI-утилита для обработки текста. ЛР 10, вариант Closure_1.

Программа читает текст из файла, применяет к нему фильтры и преобразования
(замена слов, добавление префикса, фильтр коротких слов) и записывает результат
в другой файл или выводит статистику на экран.

## Вариант и предметная область

- Вариант ЛР 10: **Closure_1**
- Предметная область: **текстовые данные**
- Тип данных на входе: строка (`str`)

## Формат входных данных

Выбран формат `.txt`, потому что данные варианта Closure_1 — это обычный текст
(строки), полей как в JSON у нас нет, поэтому текстовый файл по строке на строку —
самый простой вариант.

Пример содержимого `data/input.txt`:

```
У меня есть кот.
Кот гуляет в большом лесу.
Я иду в большой лес.
Первая строка
Вторая строка
Кот спит на ковре у окна.
```

## Структура проекта

```
text-cli/
├── main.py              # точка входа (CLI)
├── requirements.txt     # зависимости
├── LICENSE              # MIT
├── README.md
├── .gitignore
├── data/
│   ├── input.txt        # входные данные (коммитятся)
│   ├── output.txt       # результат (в .gitignore)
│   └── app.log          # журнал (в .gitignore)
├── src/
│   └── textcli/
│       ├── __init__.py
│       ├── factories.py     # фабрики-замыкания (Задание 1 ЛР 8)
│       ├── decorators.py    # декораторы (Задание 2 ЛР 8)
│       ├── analyzers.py     # класс-анализатор (Задание 3 ЛР 8)
│       └── pipeline.py      # класс-конвейер (Задание 4 ЛР 8)
└── tests/
    ├── __init__.py
    ├── test_factories.py
    ├── test_decorators.py
    ├── test_analyzers.py
    └── test_pipeline.py
```

## Установка

Нужен Python 3.10 или новее.

```
git clone https://github.com/Anuusyff/text-cli.git
cd text-cli
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Примеры запуска

1. Статистика по тексту:
```
python main.py -i data/input.txt --mode stats
```
2. Обработка текста (замена слова + префикс):
```
python main.py -i data/input.txt -o data/out2.txt --mode process --prefix ">> " --replace "кот" "пёс"
```
3. Режим analyze — история операций и размер текста:
```
python main.py -i data/input.txt --mode analyze --prefix ">> "
```
4. Подробный вывод (--verbose):
```
python main.py -i data/input.txt --mode process --min-length 3 -v
```
5. Справка по всем аргументам:
```
python main.py --help
```

## Таблица аргументов CLI

| Аргумент | Короткий | Тип | По умолчанию | Назначение |
|---|---|---|---|---|
| `--input` | `-i` | str | — (обязательный) | путь к входному файлу |
| `--output` | `-o` | str | `data/output.txt` | путь к выходному файлу |
| `--mode` | `-m` | choices | `process` | режим: process / analyze / stats |
| `--prefix` | — | str | None | префикс к каждой строке |
| `--replace` | — | 2 строки | None | замена слова (что на что) |
| `--min-length` | — | int | None | убрать слова короче этого значения |
| `--verbose` | `-v` | флаг | False | подробный вывод |

## Коды выхода

| Код | Когда возникает |
|---|---|
| 0 | успех; также пустой файл (с предупреждением) |
| 1 | файл не найден или путь указывает на папку |
| 2 | нет прав на запись |
| 3 | файл не читается (неверный формат) |

## Как запустить тесты

```
python -m unittest discover -s tests -v
```

## Отчёт

### История коммитов

```
* 1ef1c1d (HEAD -> main) fix: handle unreadable file encoding and empty file warning
* 7f08840 (origin/main) chore: ignore test output file
* 948cc19 (tag: v1.0.0) docs: write README with usage examples
*   32c526d merge: add robust file handling and logging
|\
| * 504f64d (feature/logging) feat: add pathlib file handling and run journal
|/
*   08d4520 merge: integrate CLI into main branch
|\
| * d5bb3b4 (feature/cli) feat: add CLI interface with argparse
|/
* 1eeca9d (feature/refactoring) chore: add sample input data
* bacef84 test: add smoke tests for factories and pipeline
* f73713f refactor: split LR8 code into modular package
* 556f92a chore: initialize project with gitignore and license

```

### Тесты

```
PS C:\Users\Ania\PycharmProjects\text-cli> python -m unittest discover -s tests -v
test_call_applies_transformer (test_analyzers.TestTextAnalyzer.test_call_applies_transformer) ... ok
test_history (test_analyzers.TestTextAnalyzer.test_history) ... ok
test_len_returns_text_length (test_analyzers.TestTextAnalyzer.test_len_returns_text_length) ... ok
test_str_returns_first_50_chars (test_analyzers.TestTextAnalyzer.test_str_returns_first_50_chars) ... ok
test_counts_calls (test_decorators.TestCountCalls.test_counts_calls) ... ok
test_keeps_name (test_decorators.TestCountCalls.test_keeps_name) ... ok
test_keeps_name (test_decorators.TestLogCalls.test_keeps_name) ... ok
test_returns_result (test_decorators.TestLogCalls.test_returns_result) ... ok
test_raises_after_all_attempts (test_decorators.TestRetry.test_raises_after_all_attempts) ... ok
test_succeeds_after_failures (test_decorators.TestRetry.test_succeeds_after_failures) ... ok
test_applies_in_order (test_factories.TestPipeline.test_applies_in_order) ... ok
test_empty_pipeline (test_factories.TestPipeline.test_empty_pipeline) ... ok
test_adds_prefix_to_each_line (test_factories.TestPrefixAdder.test_adds_prefix_to_each_line) ... ok
test_empty_text (test_factories.TestPrefixAdder.test_empty_text) ... ok
test_no_match (test_factories.TestReplacer.test_no_match) ... ok
test_replaces_word (test_factories.TestReplacer.test_replaces_word) ... ok
test_empty_input (test_factories.TestWordFilter.test_empty_input) ... ok
test_filters_short_words (test_factories.TestWordFilter.test_filters_short_words) ... ok
test_empty_processor (test_pipeline.TestTextProcessor.test_empty_processor) ... ok
test_iter_gives_functions (test_pipeline.TestTextProcessor.test_iter_gives_functions) ... ok
test_len (test_pipeline.TestTextProcessor.test_len) ... ok
test_process_applies_all (test_pipeline.TestTextProcessor.test_process_applies_all) ... ok

----------------------------------------------------------------------
Ran 22 tests in 0.005s

OK
```

### Проверка негативных сценариев

```
# 1. Нет файла → код 1
PS> python main.py -i missing.txt
Ошибка: файл не найден: missing.txt
PS> echo \$LASTEXITCODE
1

# 2. Путь — папка → код 1
PS> python main.py -i data/
Ошибка: это папка, а не файл: data
PS> echo $LASTEXITCODE
1

# 3. Пустой файл → предупреждение + код 0
PS> python main.py -i data/empty.txt
Предупреждение: файл пустой: data\empty.txt
Фильтры не заданы — возвращаю исходные данные без изменений
Результат записан в data\output.txt
PS> echo $LASTEXITCODE
0

# 4. Битый файл → код 3
PS> python main.py -i data/broken.txt
Ошибка: файл не читается в UTF-8 (неверный формат): data\broken.txt
PS> echo $LASTEXITCODE
3

# 5. Нет прав на запись → код 2
PS> python main.py -i data/input.txt -o C:/Windows/System32/out.txt
Фильтры не заданы — возвращаю исходные данные без изменений
Ошибка: нет прав на запись: C:\Windows\System32\out.txt
PS> echo $LASTEXITCODE
2

# 6. Успех → код 0
PS> python main.py -i data/input.txt -o data/output.txt --mode process --prefix ">> " --replace "кот" "пёс"
Результат записан в data\output.txt
PS> echo $LASTEXITCODE
0
```

### Пример журнала data/app.log

```
2026-12-13 21:52:39,427 | INFO | Запуск: режим=stats, вход=data\input.txt, выход=data\output.txt
2026-12-13 21:52:39,457 | INFO | Успешно: результат записан в data\output.txt
2026-12-13 21:52:54,312 | INFO | Запуск: режим=process, вход=data\input.txt, выход=data\out2.txt
2026-12-13 21:52:54,313 | INFO | Успешно: результат записан в data\out2.txt
2026-12-13 21:53:07,347 | INFO | Запуск: режим=process, вход=data\nosuchfile.txt, выход=data\output.txt
2026-12-13 21:53:07,348 | ERROR | Файл не найден: data\nosuchfile.txt
2026-12-13 22:19:38,074 | INFO | Запуск: режим=stats, вход=data\input.txt, выход=data\output.txt
2026-12-13 22:19:38,090 | INFO | Успешно: результат записан в data\output.txt
2026-12-13 22:19:52,295 | INFO | Запуск: режим=process, вход=data\input.txt, выход=data\out2.txt
2026-12-13 22:19:52,296 | INFO | Успешно: результат записан в data\out2.txt
```

## Отладка

В ходе отладки buggy_closure1.py (вариант Closure_1) найдено и исправлено 7 ошибок:

1. create_replacer — replace() вызывался с параметром count=1 и заменял
   только первое вхождение слова вместо всех.
2. create_prefix_adder — префикс добавлялся к каждому слову через split(),
   а не к каждой строке текста.
3. create_word_filter — условие len(word) > min_length вместо >=,
   из-за чего удалялись слова длиной ровно min_length.
4. create_pipeline — обход reversed(funcs) менял порядок применения
   преобразователей на обратный.
5. TextAnalyzer.__init__ — мутабельный аргумент по умолчанию history=[],
   из-за чего все экземпляры делили одну историю.
6. TextAnalyzer.__str__ — возвращал адрес объекта вместо первых 50 символов текста.
7. TextProcessor.process — не было return current, метод возвращал None.

Отладка выполнена в PyCharm: точки останова, пошаговое выполнение, просмотр
значений переменных в панели Debug. Детали по каждому багу — в REPORT_DEBUGGING.md.

## Профилирование

Профилирование выполнено с помощью cProfile и timeit по трём режимам:
process, analyze, stats. Результаты — в prof_process.prof, prof_analyze.prof,
prof_stats.prof и REPORT_PROFILING.md.

Команды для профилирования:

```
python -m cProfile -s cumulative main.py -i data/input.txt --mode process
python -m timeit -n 5 -r 3 "import subprocess, sys; subprocess.run([sys.executable, 'main.py', '-i', r'data\input.txt', '-m', 'stats'], capture_output=True)"
```

Главный вывод: 60–90 % времени занимает импорт модулей, а не обработка текста.
Рекомендация по оптимизации — ленивый импорт модулей конвейера в ветке
выбранного режима.

## Автор

Баженова Анна, группа ИТ-3
