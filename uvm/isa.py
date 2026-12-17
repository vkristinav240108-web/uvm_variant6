"""
Спецификация учебной виртуальной машины (УВМ), Вариант №6.
Содержит коды команд, размеры полей и битовые раскладки.
"""

# Коды команд (поле A)
OP_LOAD_CONST = 207   # Загрузка константы
OP_READ_MEM = 174     # Чтение значения из памяти
OP_WRITE_MEM = 39     # Запись значения в память
OP_SHIFT_LEFT = 223   # Побитовый логический сдвиг влево

# Размеры команд в байтах
CMD_SIZE_LOAD_CONST = 4
CMD_SIZE_READ_MEM = 5
CMD_SIZE_WRITE_MEM = 5
CMD_SIZE_SHIFT_LEFT = 6

# Имена команд для ассемблера
MNEMONIC_TO_OP = {
    "LOAD_CONST": OP_LOAD_CONST,
    "READ_MEM": OP_READ_MEM,
    "WRITE_MEM": OP_WRITE_MEM,
    "SHIFT_LEFT": OP_SHIFT_LEFT,
}

OP_TO_MNEMONIC = {v: k for k, v in MNEMONIC_TO_OP.items()}


def bits(value: int, low: int, high: int) -> int:
    """Извлечь биты [low..high] включительно из целого числа."""
    width = high - low + 1
    return (value >> low) & ((1 << width) - 1)


def pack_bits(fields: list[tuple[int, int, int]]) -> int:
    """
    Упаковать поля в одно целое число.
    fields: список кортежей (значение, low_bit, high_bit).
    """
    result = 0
    for value, low, high in fields:
        width = high - low + 1
        if value < 0 or value >= (1 << width):
            raise ValueError(f"Значение {value} не помещается в поле {width} бит")
        result |= value << low
    return result