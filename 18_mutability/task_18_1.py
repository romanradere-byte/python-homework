# Задача 18.1. Дефолтний аргумент-список — класична пастка.
# Пояснення: дефолтні аргументи створюються один раз при оголошенні функції,
# а не при кожному виклику. Тому всі виклики без аргументу ділять один список,
# і він накопичується між викликами.
# Виправлення: використовувати None як дефолт і створювати новий список всередині.

def add_item_broken(val, lst=[]):
    lst.append(val)
    return lst

def add_item(val, lst=None):
    if lst is None:
        lst = []
    lst.append(val)
    return lst

print(add_item_broken(1))
print(add_item_broken(2))

print(add_item(1))
print(add_item(2))
