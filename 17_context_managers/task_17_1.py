# Задача 17.1. with для файлу — у якій ситуації важливо.
# Версія без with: якщо між open і close стався виняток — файл лишається відкритим.
# Версія з with: файл закривається гарантовано, навіть при винятку.

import os
import tempfile

path = tempfile.mktemp()
with open(path, "w") as f:
    f.write("hello")

f = open(path)
try:
    _ = f.read()
    raise RuntimeError("boom")
    f.close()
except RuntimeError:
    print("without with, closed:", f.closed)
f.close()

try:
    with open(path) as f:
        _ = f.read()
        raise RuntimeError("boom")
except RuntimeError:
    print("with 'with', closed:", f.closed)

os.remove(path)
