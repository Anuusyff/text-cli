# text-cli

CLI-утилита для обработки текста. ЛР 10, вариант Closure_1.

## Возможности

Утилита читает текстовый файл, применяет цепочку преобразований
и записывает результат. Каждый запуск фиксируется в журнале `data/app.log`.

Режимы работы:

- **process** — конвейер преобразований: замена подстрок (`--replace OLD NEW`),
  добавление префикса к строкам (`--prefix`), фильтрация коротких слов (`--min-length`);
- **analyze** — анализатор с историей применённых операций и размером текста;
- **stats** — статистика: символы, слова, непустые строки, уникальные слова,
  топ-3 частых слова, самое длинное слово.

## Установка

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Примеры запуска

```bash
# конвейер с подробным выводом
python main.py -i data/input.txt -o data/output.txt --mode process -v --min-length 3

# анализ с префиксом
python main.py -i data/input.txt --mode analyze --prefix ">> "

# статистика
python main.py -i data/input.txt --mode stats
```

## Коды выхода

- `0` — успешное завершение;
- `1` — ошибка чтения входного файла (не найден, нет прав и т. п.);
- `2` — ошибка записи выходного файла.

## Структура проекта

```text
text-cli/
├── main.py              # точка входа CLI
├── src/textcli/         # пакет: фабрики, конвейер, анализаторы, декораторы
├── tests/               # smoke-тесты
├── data/                # входные и выходные файлы, журнал app.log
├── requirements.txt
└── README.md
```

## Автор

Anuusyff — [github.com/Anuusyff](https://github.com/Anuusyff)
