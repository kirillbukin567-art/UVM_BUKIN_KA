"""Интерфейс командной строки ассемблера."""
import argparse
from pathlib import Path

from .codec import encode
from .parser import parse


def main():
    """Собрать программу, записать код и при запросе показать байты."""
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("source", type=Path)
    cli.add_argument("output", type=Path)
    cli.add_argument("--test", action="store_true")
    args = cli.parse_args()
    try:
        program = parse(args.source.read_text(encoding="utf-8-sig"))
        blocks = [encode(item) for item in program]
        args.output.write_bytes(b"".join(blocks))
        print(f"Команд: {len(program)}")
        if args.test:
            for block in blocks:
                print(", ".join(f"0x{byte:02X}" for byte in block))
    except (OSError, ValueError) as error:
        cli.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
