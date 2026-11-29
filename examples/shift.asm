# 5 << 3 = 40. Нулевой сдвиг сохраняет результат.
acc = 5
mem[100] = acc
acc = 3
mem[100] <<= acc
acc = 0
mem[100] <<= acc

# Единица достигает старшего бита. Ещё один сдвиг даёт ноль.
acc = 1
mem[101] = acc
acc = 31
mem[101] <<= acc
acc = 0
acc = mem[acc + 101]
mem[102] = acc
acc = 1
mem[102] <<= acc
