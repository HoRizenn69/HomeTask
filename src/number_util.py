"""Разбор числовых литералов варианта 16."""


def parse_number(text: str) -> int | float:
    """
    Преобразует текст числа в int или float.

    Args:
        text: Литерал из грамматики варианта 16.

    Returns:
        Числовое значение Python.
    """
    lower = text.lower()
    if "e" in lower or "." in text:
        return float(text)
    return int(text)