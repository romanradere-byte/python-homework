# Задача 5.2. Лічильник.
# Напишіть make_counter() — кожен виклик повертає наступне число (1, 2, 3...).
# Стан — у замиканні, не в глобальній змінній.

def make_counter():
    n = 0
    def tick():
        nonlocal n
        n += 1
        return n
    return tick

counter = make_counter()
print(counter())
print(counter())
print(counter())
