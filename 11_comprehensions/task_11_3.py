# Задача 11.3. Частота слів через dict comprehension.
# Дано рядок. Поверніть словник {слово: кількість}, слова в нижньому регістрі.

import re

def word_freq(text):
    words = re.findall(r"\w+", text.lower())
    return {w: words.count(w) for w in set(words)}

print(word_freq("Hello hello world. World!"))
