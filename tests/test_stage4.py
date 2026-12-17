"""
Тест Этапа 4: проверка команды SHIFT_LEFT (побитовый сдвиг влево).
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from uvm.parser import parse_program
from uvm.encoder import encode_program
from uvm.decoder import decode_program
from uvm.cpu import CPU


def main():
    asm = (ROOT / "examples" / "shift_test.asm").read_text(encoding="utf-8")
    program = parse_program(asm)
    binary = encode_program(program)
    decoded = decode_program(binary)

    cpu = CPU()
    cpu.execute(decoded)

    assert cpu.memory.read(10) == 5, "Первый операнд должен быть 5"
    assert cpu.memory.read(20) == 3, "Сдвиг должен быть 3"
    assert cpu.memory.read(30) == 40, "Результат 5 << 3 должен быть 40"

    print("OK: Этап 4 — сдвиг влево (SHIFT_LEFT) работает корректно.")
    print("Результат: 5 << 3 = 40 сохранён в ячейку [30].")


if __name__ == "__main__":
    main()