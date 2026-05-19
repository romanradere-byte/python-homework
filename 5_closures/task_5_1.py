# Задача 5.1. Фабрика множників.
# Напишіть make_multiplier(k) — повертає функцію, що множить аргумент на k.

def make_multiplier(k):
    def f(x):
        return x * k
    return f

double = make_multiplier(2)
triple = make_multiplier(3)
print(double(5))
print(triple(5))
