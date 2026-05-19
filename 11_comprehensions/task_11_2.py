# Задача 11.2. Прості числа однорядково.
# Поверніть список простих до N через один list comprehension.

def primes(n):
    return [x for x in range(2, n + 1)
            if all(x % d != 0 for d in range(2, int(x**0.5) + 1))]

print(primes(20))
