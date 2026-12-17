#!/usr/bin/env python3
"""
Ассемблер УВМ (Вариант №6).
Этап 2: трансляция IR в машинный код (байты) и запись в двоичный файл.
"""

import argparse
import sys
from pathlib import Path

from uvm.parser import parse_program, format_ir, AsmSyntaxError
from uvm.encoder import encode_program, format_bytes


def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Ассемблер УВМ (Вариант №6)")
    p.add_argument("source", help="Путь к исходному файлу с текстом программы")
    p.add_argument("output", help="Путь к двоичному файлу-результату")
    p.add_argument(
        "--test",
        action="store_true",
        help="Режим тестирования: вывести IR и байты на экран",
    )
    return p


def main() -> int:
    args = build_arg_parser().parse_args()
    src_path = Path(args.source)
    if not src_path.is_file():
        print(f"Ошибка: файл не найден: {src_path}", file=sys.stderr)
        return 1

    text = src_path.read_text(encoding="utf-8")
    try:
        program = parse_program(text)
    except AsmSyntaxError as e:
        print(f"Ошибка синтаксиса: {e}", file=sys.stderr)
        return 2

    binary = encode_program(program)
    Path(args.output).write_bytes(binary)

    if args.test:
        print("=== Промежуточное представление (IR) ===")
        print(format_ir(program))
        print(f"=== Всего команд: {len(program)} ===")
        print("=== Машинный код (байты) ===")
        print(format_bytes(binary))
        print(f"=== Всего байт: {len(binary)} ===")

    print(f"Ассемблировано команд: {len(program)}")
    print(f"Записано байт в {args.output}: {len(binary)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())