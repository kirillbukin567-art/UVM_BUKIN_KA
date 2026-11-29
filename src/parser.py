"""Разбор алгебраической записи команд УВМ."""
import re

from .isa import Instruction, Op

NUMBER = r"([0-9]+)"
PATTERNS = {
    Op.LOAD: rf"acc\s*=\s*{NUMBER}",
    Op.READ: rf"acc\s*=\s*mem\s*\[\s*acc\s*\+\s*{NUMBER}\s*\]",
    Op.STORE: rf"mem\s*\[\s*{NUMBER}\s*\]\s*=\s*acc",
    Op.SHIFT: rf"mem\s*\[\s*{NUMBER}\s*\]\s*<<=\s*acc",
}


def parse_line(line):
    """Распознать одну инструкцию и проверить ширину операнда."""
    for op, pattern in PATTERNS.items():
        match = re.fullmatch(pattern, line)
        if match:
            operand = int(match[1])
            if operand >= 1 << op.bits:
                raise ValueError("операнд не помещается в поле B")
            return Instruction(op, operand)
    raise ValueError("неизвестная запись команды")


def parse(source):
    """Пропустить комментарии и добавить номер строки к диагностике."""
    program = []
    for number, line in enumerate(source.splitlines(), start=1):
        code = line.partition("#")[0].strip()
        if code:
            try:
                program.append(parse_line(code))
            except ValueError as error:
                raise ValueError(f"строка {number}: {error}") from error
    return program
