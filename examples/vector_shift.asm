; Этап 5: поэлементный побитовый сдвиг влево двух векторов длины 10
; Вектор A: адреса 10..19
; Вектор B: адреса 20..29
; Вектор C (результат): адреса 30..39

; --- Заполняем вектор A ---
LOAD_CONST r1, 1
WRITE_MEM [10], r1
LOAD_CONST r1, 2
WRITE_MEM [11], r1
LOAD_CONST r1, 3
WRITE_MEM [12], r1
LOAD_CONST r1, 4
WRITE_MEM [13], r1
LOAD_CONST r1, 5
WRITE_MEM [14], r1
LOAD_CONST r1, 6
WRITE_MEM [15], r1
LOAD_CONST r1, 7
WRITE_MEM [16], r1
LOAD_CONST r1, 8
WRITE_MEM [17], r1
LOAD_CONST r1, 9
WRITE_MEM [18], r1
LOAD_CONST r1, 10
WRITE_MEM [19], r1

; --- Заполняем вектор B (сдвиги) ---
LOAD_CONST r1, 1
WRITE_MEM [20], r1
LOAD_CONST r1, 2
WRITE_MEM [21], r1
LOAD_CONST r1, 3
WRITE_MEM [22], r1
LOAD_CONST r1, 4
WRITE_MEM [23], r1
LOAD_CONST r1, 5
WRITE_MEM [24], r1
LOAD_CONST r1, 6
WRITE_MEM [25], r1
LOAD_CONST r1, 7
WRITE_MEM [26], r1
LOAD_CONST r1, 8
WRITE_MEM [27], r1
LOAD_CONST r1, 9
WRITE_MEM [28], r1
LOAD_CONST r1, 10
WRITE_MEM [29], r1

; --- Поэлементный сдвиг: C[i] = A[i] << B[i] ---
LOAD_CONST r5, 10
SHIFT_LEFT r0, [r5 + 0], [20]
WRITE_MEM [30], r0

LOAD_CONST r5, 11
SHIFT_LEFT r0, [r5 + 0], [21]
WRITE_MEM [31], r0

LOAD_CONST r5, 12
SHIFT_LEFT r0, [r5 + 0], [22]
WRITE_MEM [32], r0

LOAD_CONST r5, 13
SHIFT_LEFT r0, [r5 + 0], [23]
WRITE_MEM [33], r0

LOAD_CONST r5, 14
SHIFT_LEFT r0, [r5 + 0], [24]
WRITE_MEM [34], r0

LOAD_CONST r5, 15
SHIFT_LEFT r0, [r5 + 0], [25]
WRITE_MEM [35], r0

LOAD_CONST r5, 16
SHIFT_LEFT r0, [r5 + 0], [26]
WRITE_MEM [36], r0

LOAD_CONST r5, 17
SHIFT_LEFT r0, [r5 + 0], [27]
WRITE_MEM [37], r0

LOAD_CONST r5, 18
SHIFT_LEFT r0, [r5 + 0], [28]
WRITE_MEM [38], r0

LOAD_CONST r5, 19
SHIFT_LEFT r0, [r5 + 0], [29]
WRITE_MEM [39], r0