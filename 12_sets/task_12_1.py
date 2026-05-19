# Задача 12.1. Спільні рядки в двох файлах.
# Виведіть рядки, що є в обох файлах (без дублів).
#
# file_a.txt: apple, banana, cherry, mango
# file_b.txt: banana, grape, cherry, peach

def common_lines(pa, pb):
    with open(pa) as f:
        a = set(f.read().splitlines())
    with open(pb) as f:
        b = set(f.read().splitlines())
    return a & b

print(common_lines("file_a.txt", "file_b.txt"))
