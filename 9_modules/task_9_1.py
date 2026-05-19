# Задача 9.1. Власний пакет.
# Структура: calc/__init__.py, calc/arith.py, calc/geo.py.
# __init__.py реекспортує всі функції через __all__.

from calc import add, sub, mul, div, area_circle, area_rect

print(add(3, 4))
print(div(10, 2))
print(area_circle(5))
print(area_rect(4, 6))
