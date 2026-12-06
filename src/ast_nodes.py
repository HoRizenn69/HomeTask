"""Узлы и типы значений транслятора."""

from typing import Any

Scalar = int | float | str
ConfigValue = Scalar | list["ConfigValue"] | dict[str, "ConfigValue"]
Statement = tuple[str, Any]