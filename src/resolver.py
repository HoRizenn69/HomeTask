"""Разрешение констант @(ИМЯ) на этапе трансляции."""

from copy import deepcopy

from src.ast_nodes import ConfigValue, Statement
from src.constants import REF_TAG, REF_TUPLE_LEN


class ConstResolver:
    """Последовательно объявляет константы и разрешает ссылки."""

    def __init__(self) -> None:
        """Создаёт пустую таблицу констант."""
        self._table: dict[str, ConfigValue] = {}

    def process(self, statements: list[Statement]) -> list[ConfigValue]:
        """
        Обрабатывает операторы и возвращает значения для XML.

        Args:
            statements: Разобранные операторы.

        Returns:
            Список значений (без объявлений констант).
        """
        values: list[ConfigValue] = []
        for kind, payload in statements:
            if kind == "const":
                self._define(*payload)
            else:
                values.append(self._resolve(payload))
        return values

    def _define(self, name: str, raw: ConfigValue) -> None:
        """Объявляет константу после разрешения её выражения."""
        resolved = self._resolve(raw)
        if name in self._table:
            raise ValueError(f"Повторное объявление константы {name}")
        self._table[name] = resolved

    def _resolve(self, node: ConfigValue) -> ConfigValue:
        """Рекурсивно подставляет константы."""
        if (
            isinstance(node, tuple)
            and len(node) == REF_TUPLE_LEN
            and node[0] == REF_TAG
        ):
            return self._lookup(node[1])
        if isinstance(node, list):
            return [self._resolve(item) for item in node]
        if isinstance(node, dict):
            return {key: self._resolve(val) for key, val in node.items()}
        return deepcopy(node)

    def _lookup(self, name: str) -> ConfigValue:
        """Возвращает значение константы или ошибку."""
        if name not in self._table:
            raise ValueError(f"Неизвестная константа {name}")
        return deepcopy(self._table[name])