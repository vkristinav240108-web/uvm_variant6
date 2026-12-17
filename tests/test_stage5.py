"""
Тест Этапа 5: проверка всех трёх примеров векторного сдвига.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from uvm.parser import parse_program
from uvm.encoder import encode_program
from uvm.decoder import decode_program
from uvm.cpu import CPU


def run_asm(name: str):
    asm = (ROOT / "examples" / name).read_text(encoding="utf-8")
    program = parse_program(asm)
    binary = encode_program(program)
    decoded = decode_program(binary)
    cpu = CPU()
    cpu.execute(decoded)
    return cpu


def get_vector(cpu, start, length=10):
    return [cpu.memory.read(start + i) for i in range(length)]


def main():
    # Пример 1: A = 1..10, B = 1..10
    cpu1 = run_asm("vector_shift.asm")
    assert get_vector(cpu1, 10) == list(range(1, 11))
    assert get_vector(cpu1, 20) == list(range(1, 11))
    assert get_vector(cpu1, 30) == [
        1 << 1, 2 << 2, 3 << 3, 4 << 4, 5 << 5,
        6 << 6, 7 << 7, 8 << 8, 9 << 9, 10 << 10,
    ]

    # Пример 2: A = [2,4,...,20], B = [1,1,2,2,...,5,5]
    cpu2 = run_asm("vector_shift_ex2.asm")
    assert get_vector(cpu2, 10) == [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
    assert get_vector(cpu2, 20) == [1, 1, 2, 2, 3, 3, 4, 4, 5, 5]
    assert get_vector(cpu2, 30) == [
        2 << 1, 4 << 1, 6 << 2, 8 << 2, 10 << 3,
        12 << 3, 14 << 4, 16 << 4, 18 << 5, 20 << 5,
    ]

    # Пример 3: A = нечётные 1..19, B = все 2
    cpu3 = run_asm("vector_shift_ex3.asm")
    assert get_vector(cpu3, 10) == [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    assert get_vector(cpu3, 20) == [2] * 10
    assert get_vector(cpu3, 30) == [x << 2 for x in [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]]

    print("OK: Этап 5 — все три примера векторного сдвига работают корректно.")


if __name__ == "__main__":
    main()