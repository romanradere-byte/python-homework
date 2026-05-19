# Задача 16.3. Знайти всі .py файли в директорії.
# Рекурсивно пройдіть теку і поверніть список повних шляхів усіх .py файлів.

import os
import sys

def find_py_files(directory):
    res = []
    for root, dirs, files in os.walk(directory):
        for fname in files:
            if fname.endswith(".py"):
                res.append(os.path.join(root, fname))
    return res

target = sys.argv[1] if len(sys.argv) > 1 else "."
for p in sorted(find_py_files(target)):
    print(p)
