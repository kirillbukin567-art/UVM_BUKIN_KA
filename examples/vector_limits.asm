# Первый вектор X: адреса 500..506.
acc = 1
mem[500] = acc
acc = 1
mem[501] = acc
acc = 3
mem[502] = acc
acc = 2
mem[503] = acc
acc = 5
mem[504] = acc
acc = 0
mem[505] = acc
acc = 7
mem[506] = acc

# Второй вектор Y: адреса 510..516.
acc = 31
mem[510] = acc
acc = 32
mem[511] = acc
acc = 30
mem[512] = acc
acc = 31
mem[513] = acc
acc = 33
mem[514] = acc
acc = 0
mem[515] = acc
acc = 2
mem[516] = acc

# Для каждого i: Y[i] = X[i] << Y[i]. Рабочая ячейка: 520.
acc = 500
acc = mem[acc + 0]
mem[520] = acc
acc = 510
acc = mem[acc + 0]
mem[520] <<= acc
acc = 520
acc = mem[acc + 0]
mem[510] = acc

acc = 500
acc = mem[acc + 1]
mem[520] = acc
acc = 510
acc = mem[acc + 1]
mem[520] <<= acc
acc = 520
acc = mem[acc + 0]
mem[511] = acc

acc = 500
acc = mem[acc + 2]
mem[520] = acc
acc = 510
acc = mem[acc + 2]
mem[520] <<= acc
acc = 520
acc = mem[acc + 0]
mem[512] = acc

acc = 500
acc = mem[acc + 3]
mem[520] = acc
acc = 510
acc = mem[acc + 3]
mem[520] <<= acc
acc = 520
acc = mem[acc + 0]
mem[513] = acc

acc = 500
acc = mem[acc + 4]
mem[520] = acc
acc = 510
acc = mem[acc + 4]
mem[520] <<= acc
acc = 520
acc = mem[acc + 0]
mem[514] = acc

acc = 500
acc = mem[acc + 5]
mem[520] = acc
acc = 510
acc = mem[acc + 5]
mem[520] <<= acc
acc = 520
acc = mem[acc + 0]
mem[515] = acc

acc = 500
acc = mem[acc + 6]
mem[520] = acc
acc = 510
acc = mem[acc + 6]
mem[520] <<= acc
acc = 520
acc = mem[acc + 0]
mem[516] = acc
