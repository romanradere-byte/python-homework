# Задача 7.1. Лог-декоратор.
# Декоратор log_call друкує ім'я функції, аргументи і результат при виклику.

def log_call(fn):
    def wrapper(*args, **kwargs):
        res = fn(*args, **kwargs)
        print(f"{fn.__name__}({args}, {kwargs}) -> {res}")
        return res
    return wrapper

@log_call
def add(a, b):
    return a + b

add(2, 3)
add(10, b=5)
