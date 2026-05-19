# Задача 1.1. Перевірка на анаграму.
# Напишіть функцію is_anagram(a, b), що повертає True якщо слова складаються
# з тих самих літер, і False — інакше.

def is_anagram(a, b):
    a = a.lower().replace(" ", "")
    b = b.lower().replace(" ", "")
    if len(a) != len(b):
        return False
    for ch in a:
        if a.count(ch) != b.count(ch):
            return False
    return True

print(is_anagram("listen", "silent"))
print(is_anagram("hello", "world"))
