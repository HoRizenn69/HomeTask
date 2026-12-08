"""Точка входа CLI: stdin → XML в файл."""

import argparse
import sys
from pathlib import Path

from lark.exceptions import LarkError

from src.constants import EXIT_OK, EXIT_SEMANTIC, EXIT_SYNTAX, EXIT_USAGE
from src.parser import parse_config
from src.resolver import ConstResolver
from src.xml_builder import build_document, to_pretty_xml


def _build_arg_parser() -> argparse.ArgumentParser:
    """Описывает ключи командной строки."""
    parser = argparse.ArgumentParser(
        description="Транслятор учебного КЯ (вариант 16) в XML",
    )
    parser.add_argument(
        "-o",
        "--output",
        required=True,
        help="Путь к выходному XML-файлу",
    )
    return parser


def _read_stdin() -> str:
    """Читает весь стандартный ввод."""
    data = sys.stdin.read()
    if not data.strip():
        raise ValueError("Пустой ввод")
    return data


def _write_output(path: str, xml_text: str) -> None:
    """Записывает XML в файл."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(xml_text, encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    """
    Запускает трансляцию.

    Args:
        argv: Аргументы командной строки (для тестов).

    Returns:
        Код завершения процесса.
    """
    parser = _build_arg_parser()
    args = parser.parse_args(argv)
    try:
        source = _read_stdin()
        statements = parse_config(source)
        resolver = ConstResolver()
        values = resolver.process(statements)
        root = build_document(values)
        xml_text = to_pretty_xml(root)
        _write_output(args.output, xml_text)
    except LarkError as err:
        print(f"Синтаксическая ошибка: {err}", file=sys.stderr)
        return EXIT_SYNTAX
    except ValueError as err:
        print(f"Ошибка: {err}", file=sys.stderr)
        return EXIT_SEMANTIC
    except OSError as err:
        print(f"Ошибка ввода-вывода: {err}", file=sys.stderr)
        return EXIT_USAGE
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())