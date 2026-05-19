# Задача 16.1. Підрахунок у файлі.
# Поверніть кількість рядків, слів і символів (без пробілів) у файлі.
#
# text.txt:
# Hello world
# This is a test file
# Python is great for scripting

def file_stats(path):
    with open(path) as f:
        text = f.read()
    lines = len(text.splitlines())
    words = len(text.split())
    chars = 0
    for ch in text:
        if ch not in (" ", "\n", "\t"):
            chars += 1
    return {"lines": lines, "words": words, "chars": chars}

print(file_stats("text.txt"))
