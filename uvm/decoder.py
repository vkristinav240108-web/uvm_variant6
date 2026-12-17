"""
Декодер машинного кода УВМ (Вариант №6) в промежуточное представление (IR).
"""

from uvm.isa import (
    OP_LOAD_CONST,
    OP_READ_MEM,
    OP_WRITE_MEM,
    OP_SHIFT_LEFT,
    OP_TO_MNEMONIC,
    bits,
)


class DecodeError(Exception):
    pass


def decode_program(data: bytes) -> list[dict]:
    """
    Декодирует весь поток байтов в список команд IR.
    Размер команды определяется по коду операции (первый байт).
    """
    program = []
    pos = 0
    n = len(data)

    while pos < n:
        opcode = data[pos]

        if opcode == OP_LOAD_CONST:
            if pos + 4 > n:
                raise DecodeError(f"Недостаточно байт для LOAD_CONST на позиции {pos}")
            chunk = data[pos:pos + 4]
            value = int.from_bytes(chunk, "little")
            program.append({
                "mnemonic": OP_TO_MNEMONIC[opcode],
                "opcode": opcode,
                "register": bits(value, 28, 30),
                "const": bits(value, 8, 27),
            })
            pos += 4

        elif opcode == OP_READ_MEM:
            if pos + 5 > n:
                raise DecodeError(f"Недостаточно байт для READ_MEM на позиции {pos}")
            chunk = data[pos:pos + 5]
            value = int.from_bytes(chunk, "little")
            program.append({
                "mnemonic": OP_TO_MNEMONIC[opcode],
                "opcode": opcode,
                "register": bits(value, 35, 37),
                "address": bits(value, 8, 34),
            })
            pos += 5

        elif opcode == OP_WRITE_MEM:
            if pos + 5 > n:
                raise DecodeError(f"Недостаточно байт для WRITE_MEM на позиции {pos}")
            chunk = data[pos:pos + 5]
            value = int.from_bytes(chunk, "little")
            program.append({
                "mnemonic": OP_TO_MNEMONIC[opcode],
                "opcode": opcode,
                "register": bits(value, 35, 37),
                "address": bits(value, 8, 34),
            })
            pos += 5

        elif opcode == OP_SHIFT_LEFT:
            if pos + 6 > n:
                raise DecodeError(f"Недостаточно байт для SHIFT_LEFT на позиции {pos}")
            chunk = data[pos:pos + 6]
            value = int.from_bytes(chunk, "little")
            program.append({
                "mnemonic": OP_TO_MNEMONIC[opcode],
                "opcode": opcode,
                "result_register": bits(value, 8, 10),
                "offset": bits(value, 11, 15),
                "address": bits(value, 16, 42),
                "index_register": bits(value, 43, 45),
            })
            pos += 6

        else:
            raise DecodeError(f"Неизвестный код операции: {opcode} на позиции {pos}")

    return program