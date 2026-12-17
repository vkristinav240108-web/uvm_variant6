; Тест Этапа 3: копирование массива с адресов 10..13 на адреса 20..23

; Заполняем исходный массив значениями 11, 22, 33, 44
LOAD_CONST r0, 11
WRITE_MEM [10], r0
LOAD_CONST r0, 22
WRITE_MEM [11], r0
LOAD_CONST r0, 33
WRITE_MEM [12], r0
LOAD_CONST r0, 44
WRITE_MEM [13], r0

; Копируем элементы из 10..13 в 20..23
READ_MEM r1, [10]
WRITE_MEM [20], r1
READ_MEM r1, [11]
WRITE_MEM [21], r1
READ_MEM r1, [12]
WRITE_MEM [22], r1
READ_MEM r1, [13]
WRITE_MEM [23], r1