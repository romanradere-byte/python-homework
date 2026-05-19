# Задача 4.1. Швидкий Фібоначчі через мемоізацію.
# Напишіть fib(n) що запам'ятовує результати у словнику. Без functools.lru_cache.

cache = {}

def fib(n):
    if n <= 1:
        return n
    if n in cache:
        return cache[n]
    cache[n] = fib(n - 1) + fib(n - 2)
    return cache[n]

print(fib(10))
print(fib(50))
print(fib(100))
