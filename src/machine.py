"""Интерпретация машинного кода в общей памяти команд и данных."""
from .codec import OPCODE_BITS
from .isa import Instruction, Op

OPCODE_MASK = (1 << OPCODE_BITS) - 1
OPERATIONS = {op.opcode: op for op in Op}
WORD_BITS = 32
WORD_MASK = (1 << WORD_BITS) - 1
ADDRESS_LIMIT = 1 << Op.STORE.bits


def check_address(address):
    """Разрешить только адреса в пространстве УВМ."""
    if not 0 <= address < ADDRESS_LIMIT:
        raise ValueError(f"адрес вне памяти: {address}")


class Machine:
    """Машина с аккумулятором и разреженной адресуемой памятью."""

    def __init__(self, code):
        if len(code) > ADDRESS_LIMIT:
            raise ValueError("программа не помещается в память")
        self.memory = dict(enumerate(code))
        self.end = len(code)
        self.pc = 0
        self.acc = 0

    def read(self, address):
        """Прочитать ячейку. Незанятые ячейки содержат ноль."""
        check_address(address)
        return self.memory.get(address, 0)

    def fetch(self):
        """Декодировать текущую команду из актуального состояния памяти."""
        op = OPERATIONS.get(self.read(self.pc) & OPCODE_MASK)
        if op is None:
            raise ValueError(f"неизвестный код операции по адресу {self.pc}")
        end = self.pc + op.size
        if end > self.end:
            raise ValueError(f"неполная команда по адресу {self.pc}")
        try:
            block = bytes(self.read(i) for i in range(self.pc, end))
        except ValueError as error:
            raise ValueError(f"некорректный байт команды {self.pc}") from error
        operand = int.from_bytes(block, "little") >> OPCODE_BITS
        if operand >= 1 << op.bits:
            raise ValueError(f"ненулевые резервные биты по адресу {self.pc}")
        self.pc = end
        return Instruction(op, operand)

    def execute(self, instruction):
        """Применить команду к аккумулятору и памяти."""
        op, value = instruction
        if op is Op.LOAD:
            self.acc = value
        elif op is Op.READ:
            self.acc = self.read(self.acc + value)
        elif op is Op.STORE:
            self.memory[value] = self.acc
        elif op is Op.SHIFT:
            original = self.read(value)
            result = 0
            if self.acc < WORD_BITS:
                result = (original << self.acc) & WORD_MASK
            self.memory[value] = result

    def run(self):
        """Исполнять команды до конца загруженной программы."""
        while self.pc < self.end:
            self.execute(self.fetch())
