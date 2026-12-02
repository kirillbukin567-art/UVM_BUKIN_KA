"""Исполнение программы УВМ и сохранение диапазона памяти в XML."""
import argparse
from pathlib import Path
from xml.etree import ElementTree as etree

from .machine import Machine, check_address


def dump(machine, path, first, last):
    """Записать адрес и значение каждой ячейки включительного диапазона."""
    root = etree.Element("memory", start=str(first), end=str(last))
    for address in range(first, last + 1):
        cell = etree.SubElement(root, "cell", address=str(address))
        cell.text = str(machine.read(address))
    etree.ElementTree(root).write(path, encoding="utf-8", xml_declaration=True)


def main():
    """Проверить аргументы, выполнить программу и записать результат."""
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("program", type=Path)
    cli.add_argument("output", type=Path)
    cli.add_argument("first", type=int)
    cli.add_argument("last", type=int)
    args = cli.parse_args()
    try:
        check_address(args.first)
        check_address(args.last)
        if args.first > args.last:
            raise ValueError("начало диапазона больше конца")
        machine = Machine(args.program.read_bytes())
        machine.run()
        dump(machine, args.output, args.first, args.last)
    except (OSError, ValueError) as error:
        cli.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
