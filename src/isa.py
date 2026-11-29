"""Описание полей команд варианта 4."""
from enum import Enum
from typing import NamedTuple


class Op(Enum):
    """Код операции, ширина поля B и длина команды в байтах."""

    LOAD = (48, 19, 4)
    READ = (103, 12, 3)
    STORE = (47, 28, 5)
    SHIFT = (114, 28, 5)

    def __init__(self, opcode, bits, size):
        self.opcode = opcode
        self.bits = bits
        self.size = size


class Instruction(NamedTuple):
    """Команда с проверенным операндом."""

    op: Op
    operand: int
