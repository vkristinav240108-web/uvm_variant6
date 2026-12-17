"""
Тест Этапа 1: проверка парсинга тестов из спецификации УВМ (Вариант №6).
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from uvm.parser import parse_program


def main():
    asm = (ROOT / "examples" / "spec_tests.asm").read_text(encoding="utf-8")
    program = parse_program(asm)

    assert len(program) == 4, f"Ожидалось 4 команды, получено {len(program)}"

    # 1. LOAD_CONST
    c1 = program[0]
    assert c1["opcode"] == 207
    assert c1["const"] == 155
    assert c1["register"] == 6

    # 2. READ_MEM
    c2 = program[1]
    assert c2["opcode"] == 174
    assert c2["address"] == 237
    assert c2["register"] == 4

    # 3. WRITE_MEM
    c3 = program[2]
    assert c3["opcode"] == 39
    assert c3["address"] == 601
    assert c3["register"] == 1

    # 4. SHIFT_LEFT
    c4 = program[3]
    assert c4["opcode"] == 223
    assert c4["result_register"] == 4
    assert c4["offset"] == 16
    assert c4["address"] == 581
    assert c4["index_register"] == 5

    print("OK: все 4 команды из спецификации разобраны корректно.")
    for i, c in enumerate(program):
        print(f"[{i}] {c}")


if __name__ == "__main__":
    main()