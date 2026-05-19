# Задача 18.2. Поверхнева vs глибока копія.
# Пояснення: поверхнева копія (copy) копіює лише зовнішній список, але
# внутрішні списки лишаються спільними об'єктами з оригіналом.
# Тому зміна original[0] відображається у shallow[0] — це той самий об'єкт.
# Глибока копія (deepcopy) рекурсивно копіює всі рівні — зміни незалежні.

import copy

original = [[1, 2], [3, 4]]
shallow = original.copy()
deep = copy.deepcopy(original)

original[0].append(99)

print("original:", original)
print("shallow: ", shallow)
print("deep:    ", deep)

print(original[0] is shallow[0])
print(original[0] is deep[0])
