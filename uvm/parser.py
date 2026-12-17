"""
Парсер текста ассемблера УВМ (Вариант №6) в промежуточное представление (IR).
IR — список словарей с полями команды.
"""

import re
from uvm.isa import MNEMONIC_TO_OP


class AsmSyntaxError(Exception):
    pass


def parse_register(token: str) -> int:
    m = re.fullmatch(r"r([0-7])", token.strip(), re.IGNORECASE)
    if not m:
        raise AsmSyntaxError(f"Ожидался регистр r0..r7, получено: {token!r}")
    return int(m.group(1))


def parse_mem_direct(token: str) -> int:
    m = re.fullmatch(r"\[\s*(\d+)\s*\]", token.strip())
    if not m:
        raise AsmSyntaxError(f"Ожидался адрес памяти [число], получено: {token!r}")
    return int(m.group(1))


def parse_mem_indexed(token: str) -> tuple[int, int]:
    """Парсит [rN + смещение] -> (номер регистра, смещение)."""
    m = re.fullmatch(r"\[\s*r([0-7])\s*\+\s*(\d+)\s*\]", token.strip(), re.IGNORECASE)
    if not m:
        raise AsmSyntaxError(
            f"Ожидался индексный адрес [rN + смещение], получено: {token!r}"
        )
    return int(m.group(1)), int(m.group(2))


def strip_comment(line: str) -> str:
    return line.split(";", 1)[0].strip()


def split_operands(rest: str) -> list[str]:
    """Разбивает строку операндов по запятым, не трогая запятые внутри скобок."""
    parts = []
    depth = 0
    current = []
    for ch in rest:
        if ch == "[":
            depth += 1
        elif ch == "]":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append("".join(current).strip())
            current = []
        else:
            current.append(ch)
    if current:
        parts.append("".join(current).strip())
    return parts


def parse_line(line: str) -> dict | None:
    line = strip_comment(line)
    if not line:
        return None

    parts = line.split(None, 1)
    mnemonic = parts[0].upper()
    if mnemonic not in MNEMONIC_TO_OP:
        raise AsmSyntaxError(f"Неизвестная команда: {mnemonic!r}")

    operands = split_operands(parts[1]) if len(parts) > 1 else []
    opcode = MNEMONIC_TO_OP[mnemonic]

    if mnemonic == "LOAD_CONST":
        if len(operands) != 2:
            raise AsmSyntaxError("LOAD_CONST требует 2 операнда: rN, константа")
        reg = parse_register(operands[0])
        const = int(operands[1])
        return {
            "mnemonic": mnemonic,
            "opcode": opcode,
            "register": reg,
            "const": const,
        }

    if mnemonic == "READ_MEM":
        if len(operands) != 2:
            raise AsmSyntaxError("READ_MEM требует 2 операнда: rN, [адрес]")
        reg = parse_register(operands[0])
        addr = parse_mem_direct(operands[1])
        return {
            "mnemonic": mnemonic,
            "opcode": opcode,
            "register": reg,
            "address": addr,
        }

    if mnemonic == "WRITE_MEM":
        if len(operands) != 2:
            raise AsmSyntaxError("WRITE_MEM требует 2 операнда: [адрес], rN")
        addr = parse_mem_direct(operands[0])
        reg = parse_register(operands[1])
        return {
            "mnemonic": mnemonic,
            "opcode": opcode,
            "address": addr,
            "register": reg,
        }

    if mnemonic == "SHIFT_LEFT":
        if len(operands) != 3:
            raise AsmSyntaxError(
                "SHIFT_LEFT требует 3 операнда: rN, [rM + смещение], [адрес]"
            )
        reg_result = parse_register(operands[0])
        reg_index, offset = parse_mem_indexed(operands[1])
        addr = parse_mem_direct(operands[2])
        return {
            "mnemonic": mnemonic,
            "opcode": opcode,
            "result_register": reg_result,
            "index_register": reg_index,
            "offset": offset,
            "address": addr,
        }

    raise AsmSyntaxError(f"Не реализовано для команды {mnemonic}")


def parse_program(text: str) -> list[dict]:
    program = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        try:
            cmd = parse_line(line)
        except Exception as e:
            raise AsmSyntaxError(f"Строка {lineno}: {e}") from e
        if cmd is not None:
            program.append(cmd)
    return program


def format_ir(program: list[dict]) -> str:
    """Человекочитаемый вывод IR для режима тестирования."""
    lines = []
    for i, cmd in enumerate(program):
        fields = ", ".join(f"{k}={v}" for k, v in cmd.items())
        lines.append(f"[{i}] {fields}")
    return "\n".join(lines)