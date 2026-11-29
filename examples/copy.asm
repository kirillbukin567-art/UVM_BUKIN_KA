# Исходный массив по адресам 100..102.
acc = 7
mem[100] = acc
acc = 300
mem[101] = acc
acc = 42
mem[102] = acc

# Перенос трёх ячеек по адресам 110..112.
acc = 100
acc = mem[acc + 0]
mem[110] = acc
acc = 100
acc = mem[acc + 1]
mem[111] = acc
acc = 100
acc = mem[acc + 2]
mem[112] = acc
