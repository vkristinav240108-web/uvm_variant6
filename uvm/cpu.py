"""
Интерпретатор УВМ (Вариант №6). Этап 4.
Реализует регистры, память данных, базовые команды и АЛУ (сдвиг влево).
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
        self.mask = 0xFFFFFFFF  # 32-битная маска для регистров

    def get_reg(self, index: int) -> int:
        if not (0 <= index < len(self.registers)):
            raise UVMError(f"Регистр вне диапазона: r{index}")
        return self.registers[index]

    def set_reg(self, index: int, value: int) -> None:
        if not (0 <= index < len(self.registers)):
            raise UVMError(f"Регистр вне диапазона: r{index}")
        self.registers[index] = value & self.mask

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
            self.set_reg(cmd["register"], cmd["const"])

        elif opcode == OP_READ_MEM:
            value = self.memory.read(cmd["address"])
            self.set_reg(cmd["register"], value)

        elif opcode == OP_WRITE_MEM:
            value = self.get_reg(cmd["register"])
            self.memory.write(cmd["address"], value)

        elif opcode == OP_SHIFT_LEFT:
            # Первый операнд: значение в памяти по адресу (регистр E + смещение C)
            addr1 = self.get_reg(cmd["index_register"]) + cmd["offset"]
            val1 = self.memory.read(addr1)
            # Второй операнд: значение в памяти по адресу D
            val2 = self.memory.read(cmd["address"])
            # Побитовый сдвиг влево
            result = (val1 << val2) & self.mask
            # Результат в регистр B
            self.set_reg(cmd["result_register"], result)

        else:
            raise UVMError(f"Неизвестная команда: opcode={opcode}")