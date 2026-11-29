"""Побайтовая сверка с четырьмя эталонами варианта 4."""
import unittest
from pathlib import Path

from src.codec import encode
from src.parser import parse


class CodecTests(unittest.TestCase):
    def test_reference_bytes(self):
        path = Path(__file__).resolve().parents[1] / "examples" / "spec.asm"
        program = parse(path.read_text(encoding="utf-8"))
        expected = ["30d20000", "674b01", "affb000000", "7220000000"]
        self.assertEqual([encode(item).hex() for item in program], expected)
