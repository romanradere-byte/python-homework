# Задача 4.3. Власний reduce (згортка).
# Реалізуйте my_reduce(fn, lst, initial=...) без використання functools.reduce.

_missing = object()

def my_reduce(fn, lst, initial=_missing):
    it = iter(lst)
    if initial is _missing:
        acc = next(it)
    else:
        acc = initial
    for x in it:
        acc = fn(acc, x)
    return acc

print(my_reduce(lambda a, b: a + b, [1, 2, 3, 4]))
print(my_reduce(lambda a, b: a * b, [1, 2, 3, 4], 1))
print(my_reduce(lambda a, b: a + b, [], 0))
