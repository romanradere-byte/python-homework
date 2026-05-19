# Задача 3.2. Гіпотеза Колатца.
# Поверніть (кількість кроків, максимальне число) для послідовності Колатца.

def collatz(n):
    steps = 0
    peak = n
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = n * 3 + 1
        steps += 1
        if n > peak:
            peak = n
    return steps, peak

print(collatz(6))
print(collatz(27))
