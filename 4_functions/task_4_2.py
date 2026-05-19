# Задача 4.2. Каррінг (currying).
# Напишіть curry(fn, arity) — повертає функцію, що збирає аргументи по одному
# і викликає fn коли їх набралося достатньо.

def curry(fn, arity):
    def inner(args):
        if len(args) >= arity:
            return fn(*args)
        def f(*new_args):
            return inner(args + list(new_args))
        return f
    return inner([])

def add(a, b, c):
    return a + b + c

curried = curry(add, 3)
print(curried(1)(2)(3))
print(curried(1, 2)(3))
