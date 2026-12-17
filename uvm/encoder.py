"""
Кодировщик команд УВМ (Вариант №6) из промежуточного представления (IR) в байты.
"""

from uvm.isa import (
    OP_LOAD_CONST,
    OP_READ_MEM,
    OP_WRITE_MEM,
    OP_SHIFT_LEFT,
    pack_bits,
)


def encode_command(cmd: dict) -> bytes:
    """Преобразует одну команду IR в байтовую последовательность (little-endian)."""
    opcode = cmd["opcode"]

    if opcode == OP_LOAD_CONST:
        # A: биты 0-7, B: биты 8-27, C: биты 28-30
        value = pack_bits([
            (opcode, 0, 7),
            (cmd["const"], 8, 27),
            (cmd["register"], 28, 30),
        ])
        return value.to_bytes(4, "little")

    if opcode == OP_READ_MEM:
        # A: биты 0-7, B: биты 8-34, C: биты 35-37
        value = pack_bits([
            (opcode, 0, 7),
            (cmd["address"], 8, 34),
            (cmd["register"], 35, 37),
        ])
        return value.to_bytes(5, "little")

    if opcode == OP_WRITE_MEM:
        # A: биты 0-7, B: биты 8-34, C: биты 35-37
        value = pack_bits([
            (opcode, 0, 7),
            (cmd["address"], 8, 34),
            (cmd["register"], 35, 37),
        ])
        return value.to_bytes(5, "little")

    if opcode == OP_SHIFT_LEFT:
        # A: биты 0-7, B: биты 8-10, C: биты 11-15,
        # D: биты 16-42, E: биты 43-45
        value = pack_bits([
            (opcode, 0, 7),
            (cmd["result_register"], 8, 10),
            (cmd["offset"], 11, 15),
            (cmd["address"], 16, 42),
            (cmd["index_register"], 43, 45),
        ])
        return value.to_bytes(6, "little")

    raise ValueError(f"Неизвестный код команды: {opcode}")


def encode_program(program: list[dict]) -> bytes:
    """Кодирует весь список команд в единый поток байтов."""
    chunks = [encode_command(cmd) for cmd in program]
    return b"".join(chunks)


def format_bytes(data: bytes) -> str:
    """Форматирует байты как в спецификации: 0xCF, 0x9B, ..."""
    return ", ".join(f"0x{b:02X}" for b in data)