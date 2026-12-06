"""Обёртка над Lark для разбора входного текста."""

from importlib import resources
from pathlib import Path

from lark import Lark
from lark.exceptions import LarkError

from src.ast_nodes import Statement
from src.transformer import ConfigTransformer


def _normalize_statements(result: object) -> list[Statement]:
    """Приводит результат Lark к списку операторов."""
    if result is None:
        return []
    if isinstance(result, list):
        return result
    return [result]


def _grammar_text() -> str:
    """Читает файл грамматики рядом с модулем."""
    path = Path(__file__).with_name("grammar.lark")
    return path.read_text(encoding="utf-8")


def build_parser() -> Lark:
    """
    Создаёт парсер Lark с трансформером.

    Returns:
        Настроенный экземпляр Lark.
    """
    return Lark(
        _grammar_text(),
        start="start",
        parser="lalr",
        transformer=ConfigTransformer(),
    )


_PARSER = build_parser()


def parse_config(text: str) -> list[Statement]:
    """
    Разбирает текст конфигурации.

    Args:
        text: Исходный текст на учебном языке.

    Returns:
        Список операторов.

    Raises:
        LarkError: При синтаксической ошибке.
    """
    parsed = _PARSER.parse(text)
    return _normalize_statements(parsed)