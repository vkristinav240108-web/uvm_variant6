"""
Интерпретатор УВМ (Вариант №6). Этап 3.
Реализует регистры, память данных и выполнение базовых команд.
"""

from uvm.memory import Memory
from uvm.isa import OP_LOAD_CONST, OP_READ_MEM, OP_WRITE_MEM, OP_SHIFT_LEFT


class UVMError(Exception):
    pass


class CPU:
    def __init__(self, memory_size: int = 1024):
        self.registers = [0] * 8
        self.memory = Memory(memory_size)
        self.pc = 0

    def get_reg(self, index: int) -> int:
        if not (0 <= index < len(self.registers)):
            raise UVMError(f"Регистр вне диапазона: r{index}")
        return self.registers[index]

    def set_reg(self, index: int, value: int) -> None:
        if not (0 <= index < len(self.registers)):
            raise UVMError(f"Регистр вне диапазона: r{index}")
        self.registers[index] = value

    def execute(self, program: list[dict]) -> None:
        """Выполнить всю программу (список IR-команд)."""
        self.pc = 0
        while self.pc < len(program):
            cmd = program[self.pc]
            self.pc += 1
            self.execute_one(cmd)

    def execute_one(self, cmd: dict) -> None:
        opcode = cmd["opcode"]

        if opcode == OP_LOAD_CONST:
            # Загрузить константу в регистр
            self.set_reg(cmd["register"], cmd["const"])

        elif opcode == OP_READ_MEM:
            # Прочитать значение из памяти в регистр
            value = self.memory.read(cmd["address"])
            self.set_reg(cmd["register"], value)

        elif opcode == OP_WRITE_MEM:
            # Записать значение регистра в память
            value = self.get_reg(cmd["register"])
            self.memory.write(cmd["address"], value)

        elif opcode == OP_SHIFT_LEFT:
            raise UVMError("Команда SHIFT_LEFT будет реализована на Этапе 4")

        else:
            raise UVMError(f"Неизвестная команда: opcode={opcode}")