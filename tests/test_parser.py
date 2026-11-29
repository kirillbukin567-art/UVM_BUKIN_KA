"""Проверки разбора исходного текста."""
import unittest
from pathlib import Path

from src.parser import parse

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


class ParserTests(unittest.TestCase):
    def test_specification(self):
        source = (EXAMPLES / "spec.asm").read_text(encoding="utf-8")
        result = [(op.opcode, value) for op, value in parse(source)]
        self.assertEqual(result, [(48, 420), (103, 662), (47, 503), (114, 64)])

    def test_diagnostic(self):
        for source in ("acc = 524288", "acc = mem[acc + 4096]", "acc = -1"):
            with self.subTest(source=source), self.assertRaisesRegex(
                ValueError, "строка 2"
            ):
                parse("# начало\n" + source)
