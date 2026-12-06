"""Тесты разрешения констант."""

import pytest

from src.parser import parse_config
from src.resolver import ConstResolver


def test_resolve_chain():
    """Константы и ссылки в словаре."""
    text = (
        '1 -> ONE\n'
        '2 -> TWO\n'
        '{SUM => @(ONE), LIST => [ @(ONE); @(TWO) ]}'
    )
    stmts = parse_config(text)
    values = ConstResolver().process(stmts)
    assert values == [{"SUM": 1, "LIST": [1, 2]}]


def test_unknown_constant_raises():
    """Неизвестная константа — ошибка."""
    stmts = parse_config("@(MISSING)")
    with pytest.raises(ValueError, match="MISSING"):
        ConstResolver().process(stmts)