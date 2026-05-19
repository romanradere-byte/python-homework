# Задача 15.3. Скільки часу пройшло.
# Дано два datetime. Поверніть рядок "X днів, Y годин, Z хвилин".

from datetime import datetime

def elapsed(start, end):
    d = end - start
    h = d.seconds // 3600
    m = (d.seconds % 3600) // 60
    return f"{d.days} днів, {h} годин, {m} хвилин"

print(elapsed(datetime(2024, 1, 1, 10, 0), datetime(2024, 1, 3, 15, 30)))
