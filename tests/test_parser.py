"""Тесты синтаксического разбора."""

import pytest
from lark.exceptions import LarkError

from src.parser import parse_config


def test_number_integer():
    """Целое число как значение."""
    stmts = parse_config("42")
    assert stmts == [("value", 42)]


def test_number_float_and_exp():
    """Дробные числа и экспонента."""
    stmts = parse_config(".5")
    assert stmts == [("value", 0.5)]
    stmts = parse_config("-1.0e2")
    assert stmts == [("value", -100.0)]


def test_string_literal():
    """Строка в двойных кавычках."""
    stmts = parse_config('"hello"')
    assert stmts == [("value", "hello")]


def test_array_nested():
    """Массив и вложенность."""
    text = '[1; "a"; [2; 3]]'
    stmts = parse_config(text)
    assert stmts[0][1] == [1, "a", [2, 3]]


def test_dict_pairs():
    """Словарь с ключами из заглавных букв."""
    text = '{HOST => "srv", PORT => 8080}'
    stmts = parse_config(text)
    assert stmts[0][1] == {"HOST": "srv", "PORT": 8080}


def test_const_decl_and_ref():
    """Объявление константы и ссылка @(ИМЯ)."""
    text = '10 -> TEN\n@(TEN)'
    stmts = parse_config(text)
    assert stmts[0] == ("const", ("TEN", 10))
    assert stmts[1] == ("value", ("ref", "TEN"))


def test_multiline_comment_ignored():
    """Многострочный комментарий |# ... #|."""
    text = '|#\nкомментарий\n#|\n7'
    stmts = parse_config(text)
    assert stmts == [("value", 7)]


def test_syntax_error_reported():
    """Неверный синтаксис вызывает LarkError."""
    with pytest.raises(LarkError):
        parse_config("{BAD => }")