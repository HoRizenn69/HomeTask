"""Построение XML из значений конфигурации."""

import xml.etree.ElementTree as ET
from xml.dom import minidom

from src.ast_nodes import ConfigValue


def _append_value(parent: ET.Element, value: ConfigValue) -> None:
    """Добавляет один элемент, соответствующий значению."""
    if isinstance(value, int):
        node = ET.SubElement(parent, "number")
        node.text = str(value)
        return
    if isinstance(value, float):
        node = ET.SubElement(parent, "number")
        node.text = repr(value)
        return
    if isinstance(value, str):
        node = ET.SubElement(parent, "string")
        node.text = value
        return
    if isinstance(value, list):
        arr = ET.SubElement(parent, "array")
        for item in value:
            item_el = ET.SubElement(arr, "item")
            _append_value(item_el, item)
        return
    if isinstance(value, dict):
        mapping = ET.SubElement(parent, "dict")
        for key, val in value.items():
            entry = ET.SubElement(mapping, "entry", key=key)
            _append_value(entry, val)
        return
    raise TypeError(f"Неизвестный тип значения: {type(value)!r}")


def build_document(values: list[ConfigValue]) -> ET.Element:
    """
    Формирует корневой элемент document.

    Args:
        values: Значения верхнего уровня.

    Returns:
        Элемент ElementTree.
    """
    root = ET.Element("document")
    for value in values:
        slot = ET.SubElement(root, "value")
        _append_value(slot, value)
    return root


def to_pretty_xml(root: ET.Element) -> str:
    """
    Сериализует дерево в UTF-8 XML с отступами.

    Args:
        root: Корневой элемент.

    Returns:
        Текст XML с объявлением кодировки.
    """
    rough = ET.tostring(root, encoding="unicode")
    parsed = minidom.parseString(rough)
    body = parsed.toprettyxml(indent="  ", encoding="utf-8")
    return body.decode("utf-8")