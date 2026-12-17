"""
Модель памяти УВМ (Вариант №6).
Память команд и память данных разделены.
"""

import xml.etree.ElementTree as ET


class Memory:
    """Память данных (массив ячеек)."""

    def __init__(self, size: int = 1024):
        self.size = size
        self.cells = [0] * size

    def read(self, address: int) -> int:
        if not (0 <= address < self.size):
            raise IndexError(f"Адрес памяти вне диапазона: {address}")
        return self.cells[address]

    def write(self, address: int, value: int) -> None:
        if not (0 <= address < self.size):
            raise IndexError(f"Адрес памяти вне диапазона: {address}")
        self.cells[address] = value

    def dump_xml(self, path: str, start: int, end: int) -> None:
        """Сохранить дамп памяти в формате XML для адресов [start..end]."""
        if start < 0 or end >= self.size or start > end:
            raise ValueError(f"Некорректный диапазон дампа: {start}-{end}")

        root = ET.Element("memory", start=str(start), end=str(end))
        for addr in range(start, end + 1):
            ET.SubElement(root, "cell", address=str(addr), value=str(self.cells[addr]))

        tree = ET.ElementTree(root)
        tree.write(path, encoding="utf-8", xml_declaration=True)