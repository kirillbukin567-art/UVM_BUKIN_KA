"""Интерфейс командной строки ассемблера."""
import argparse
from pathlib import Path

from .parser import parse


def main():
    """Прочитать исходный текст и показать поля команд в режиме теста."""
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("source", type=Path)
    cli.add_argument("output", type=Path)
    cli.add_argument("--test", action="store_true")
    args = cli.parse_args()
    try:
        program = parse(args.source.read_text(encoding="utf-8-sig"))
        if args.test:
            for op, operand in program:
                print(f"A={op.opcode}, B={operand}")
    except (OSError, ValueError) as error:
        cli.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
