"""Преобразование дерева разбора Lark в структуры данных."""

from lark import Token, Transformer, v_args

from src.ast_nodes import ConfigValue, Statement
from src.number_util import parse_number


def _unquote_string(raw: str) -> str:
    """Снимает кавычки и раскрывает простые escape-последовательности."""
    body = raw[1:-1]
    return (
        body.replace("\\n", "\n")
        .replace("\\t", "\t")
        .replace("\\r", "\r")
        .replace('\\"', '"')
        .replace("\\\\", "\\")
    )


@v_args(inline=True)
class ConfigTransformer(Transformer):
    """Строит список операторов и вложенные значения."""

    def start(self, *items: Statement) -> list[Statement]:
        """Корень: последовательность операторов."""
        return list(items)

    def value(self, inner: ConfigValue) -> ConfigValue:
        """Возвращает содержимое альтернативы value."""
        return inner

    def statement(self, item: Statement | ConfigValue) -> Statement:
        """Один оператор (объявление или значение)."""
        if isinstance(item, tuple) and item[0] == "const":
            return item
        return ("value", item)

    def const_decl(self, value: ConfigValue, _arrow, name: Token) -> Statement:
        """Константа: значение -> ИМЯ."""
        return ("const", (str(name), value))

    def array(self, items=None) -> list[ConfigValue]:
        """Массив в квадратных скобках."""
        if items is None:
            return []
        return list(items)

    def array_items(self, *values: ConfigValue) -> list[ConfigValue]:
        """Элементы массива через точку с запятой."""
        return list(values)

    def dict(self, items=None) -> dict[str, ConfigValue]:
        """Словарь в фигурных скобках."""
        if items is None:
            return {}
        return dict(items)

    def dict_items(self, *pairs: tuple[str, ConfigValue]) -> list[tuple]:
        """Пары ключ => значение."""
        return list(pairs)

    def dict_pair(self, name: Token, _arrow, value: ConfigValue) -> tuple:
        """Одна пара словаря."""
        return (str(name), value)

    def const_ref(self, name: Token) -> tuple[str, str]:
        """Ссылка @(ИМЯ) на константу."""
        return ("ref", str(name))

    def number_lit(self, token: Token) -> ConfigValue:
        """Числовой литерал."""
        return parse_number(str(token))

    def string_lit(self, token: Token) -> str:
        """Строковый литерал."""
        return _unquote_string(str(token))