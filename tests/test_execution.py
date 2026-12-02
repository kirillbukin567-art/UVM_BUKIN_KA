"""Сквозные проверки программ через оба интерфейса командной строки."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as etree

from src.machine import Machine

ROOT = Path(__file__).resolve().parents[1]


def run_example(name, first, last):
    """Собрать исходник, исполнить бинарный файл и прочитать XML."""
    with tempfile.TemporaryDirectory() as folder:
        binary = Path(folder) / "program.bin"
        dump = Path(folder) / "memory.xml"
        source = ROOT / "examples" / f"{name}.asm"
        for module, args in (
            ("assembler", [source, binary]),
            ("interpreter", [binary, dump, str(first), str(last)]),
        ):
            subprocess.run(
                [sys.executable, "-m", f"src.{module}", *args],
                cwd=ROOT, check=True, capture_output=True,
            )
        root = etree.parse(dump).getroot()
        return [(int(c.attrib["address"]), int(c.text)) for c in root]


class ExecutionTests(unittest.TestCase):
    def test_copy(self):
        cells = run_example("copy", 110, 112)
        self.assertEqual(cells, [(110, 7), (111, 300), (112, 42)])

    def test_instruction_memory_is_writable(self):
        code = bytes.fromhex("30010000 2f05000000 30000000")
        machine = Machine(code)
        machine.run()
        self.assertEqual(machine.acc, 4)

    def test_invalid_code(self):
        for code in (b"\xff", b"\x30", bytes.fromhex("300000ff")):
            with self.subTest(code=code), self.assertRaises(ValueError):
                Machine(code).run()

    def test_shift(self):
        cells = run_example("shift", 100, 102)
        self.assertEqual(cells, [(100, 40), (101, 2147483648), (102, 0)])

    def test_vectors(self):
        cases = (
            ("vector_basic",
             [1, 2, 3, 4, 5, 6, 7],
             [1, 4, 12, 32, 20, 12, 7]),
            ("vector_mixed",
             [0, 9, 12, 1, 17, 255, 8],
             [0, 9, 48, 128, 34, 2040, 128]),
            ("vector_limits",
             [1, 1, 3, 2, 5, 0, 7],
             [2147483648, 0, 3221225472, 0, 0, 0, 28]),
        )
        for name, first, result in cases:
            with self.subTest(program=name):
                cells = dict(run_example(name, 500, 516))
                self.assertEqual([cells[i] for i in range(500, 507)], first)
                self.assertEqual([cells[i] for i in range(510, 517)], result)
