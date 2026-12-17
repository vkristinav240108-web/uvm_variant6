#!/usr/bin/env python3
"""
Интерпретатор УВМ (Вариант №6). Этап 3.
Принимает бинарный файл, выполняет программу и сохраняет дамп памяти в XML.
"""

import argparse
import sys
from pathlib import Path

from uvm.decoder import decode_program, DecodeError
from uvm.cpu import CPU, UVMError


def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Интерпретатор УВМ (Вариант №6)")
    p.add_argument("binary", help="Путь к бинарному файлу с программой")
    p.add_argument("dump", help="Путь к XML-файлу для дампа памяти")
    p.add_argument(
        "range",
        help="Диапазон адресов памяти для дампа в формате START-END (например, 0-100)",
    )
    return p


def parse_range(text: str) -> tuple[int, int]:
    parts = text.split("-")
    if len(parts) != 2:
        raise ValueError(f"Ожидался диапазон START-END, получено: {text!r}")
    return int(parts[0]), int(parts[1])


def main() -> int:
    args = build_arg_parser().parse_args()

    bin_path = Path(args.binary)
    if not bin_path.is_file():
        print(f"Ошибка: бинарный файл не найден: {bin_path}", file=sys.stderr)
        return 1

    data = bin_path.read_bytes()
    try:
        program = decode_program(data)
    except DecodeError as e:
        print(f"Ошибка декодирования: {e}", file=sys.stderr)
        return 2

    try:
        start, end = parse_range(args.range)
    except ValueError as e:
        print(f"Ошибка диапазона: {e}", file=sys.stderr)
        return 3

    cpu = CPU()
    try:
        cpu.execute(program)
    except (UVMError, IndexError) as e:
        print(f"Ошибка выполнения: {e}", file=sys.stderr)
        return 4

    cpu.memory.dump_xml(args.dump, start, end)

    print(f"Выполнено команд: {len(program)}")
    print(f"Дамп памяти [{start}..{end}] сохранён в {args.dump}")
    return 0


if __name__ == "__main__":
    sys.exit(main())