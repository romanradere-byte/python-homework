# Задача 3.1. Усі прості числа до N (Решето Ератосфена).
# Поверніть список усіх простих чисел від 2 до N.

def primes_up_to(n):
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    i = 2
    while i * i <= n:
        if sieve[i]:
            j = i * i
            while j <= n:
                sieve[j] = False
                j += i
        i += 1
    res = []
    for i in range(2, n + 1):
        if sieve[i]:
            res.append(i)
    return res

print(primes_up_to(20))
