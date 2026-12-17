"""
Тест Этапа 2: проверка машинного кода (байтов) на тестах из спецификации УВМ.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from uvm.parser import parse_program
from uvm.encoder import encode_program, format_bytes


EXPECTED = (
    "0xCF, 0x9B, 0x00, 0x60, "
    "0xAE, 0xED, 0x00, 0x00, 0x20, "
    "0x27, 0x59, 0x02, 0x00, 0x08, "
    "0xDF, 0x84, 0x45, 0x02, 0x00, 0x28"
)


def main():
    asm = (ROOT / "examples" / "spec_tests.asm").read_text(encoding="utf-8")
    program = parse_program(asm)
    binary = encode_program(program)
    actual = format_bytes(binary)

    assert actual == EXPECTED, (
        f"Байты не совпадают!\nОжидалось: {EXPECTED}\nПолучено:  {actual}"
    )
    print("OK: машинный код полностью совпадает со спецификацией УВМ.")
    print(actual)
    print(f"Всего байт: {len(binary)}")


if __name__ == "__main__":
    main()