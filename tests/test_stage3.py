"""
Тест Этапа 3: интерпретатор, память, копирование массива, XML-дамп.
"""

import sys
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from uvm.parser import parse_program
from uvm.encoder import encode_program
from uvm.decoder import decode_program
from uvm.cpu import CPU


def main():
    # 1. Ассемблируем программу копирования массива
    asm = (ROOT / "examples" / "copy_array.asm").read_text(encoding="utf-8")
    program = parse_program(asm)
    binary = encode_program(program)

    # 2. Декодируем обратно (проверка цикла encode -> decode)
    decoded = decode_program(binary)
    assert len(decoded) == len(program) == 16

    # 3. Выполняем
    cpu = CPU()
    cpu.execute(decoded)

    # 4. Проверяем исходный и целевой массивы
    for i, expected in enumerate([11, 22, 33, 44]):
        assert cpu.memory.read(10 + i) == expected
        assert cpu.memory.read(20 + i) == expected

    # 5. Сохраняем XML и проверяем его структуру
    dump_path = ROOT / "test_dump.xml"
    cpu.memory.dump_xml(str(dump_path), 0, 30)
    tree = ET.parse(dump_path)
    root = tree.getroot()
    assert root.tag == "memory"

    cells = {int(c.attrib["address"]): int(c.attrib["value"])
             for c in root.findall("cell")}
    for i, expected in enumerate([11, 22, 33, 44]):
        assert cells[10 + i] == expected
        assert cells[20 + i] == expected

    dump_path.unlink()  # удалить временный файл
    print("OK: Этап 3 — копирование массива и XML-дамп работают корректно.")


if __name__ == "__main__":
    main()