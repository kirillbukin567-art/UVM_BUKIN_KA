"""Упаковка полей УВМ в машинное слово."""
OPCODE_BITS = 7


def encode(instruction):
    """Поместить A в младшие биты, B выше и выдать младший байт первым."""
    op, operand = instruction
    word = op.opcode | (operand << OPCODE_BITS)
    return word.to_bytes(op.size, "little")
