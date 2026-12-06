"""Тесты генерации XML."""

import subprocess
import sys
from pathlib import Path

from src.parser import parse_config
from src.resolver import ConstResolver
from src.xml_builder import build_document, to_pretty_xml


def test_xml_contains_elements():
    """XML содержит ожидаемые теги."""
    stmts = parse_config('{ID => 1, TITLE => "x"}')
    values = ConstResolver().process(stmts)
    xml_text = to_pretty_xml(build_document(values))
    assert "<dict>" in xml_text
    assert 'key="ID"' in xml_text
    assert "<string>x</string>" in xml_text


def test_cli_writes_file(tmp_path: Path):
    """CLI читает stdin и пишет XML в файл."""
    out = tmp_path / "out.xml"
    cmd = [
        sys.executable,
        "-m",
        "src.main",
        "-o",
        str(out),
    ]
    proc = subprocess.run(
        cmd,
        input='{A => 1}',
        text=True,
        capture_output=True,
        cwd=Path(__file__).resolve().parents[1],
        check=False,
    )
    assert proc.returncode == 0
    assert "<number>1</number>" in out.read_text(encoding="utf-8")