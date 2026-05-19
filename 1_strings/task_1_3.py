# Задача 1.3. Найдовший рядок без повторів.
# Знайдіть найдовшу підстрічку, де всі символи унікальні.

def longest_unique(s):
    best = ""
    for i in range(len(s)):
        cur = ""
        for j in range(i, len(s)):
            if s[j] in cur:
                break
            cur += s[j]
        if len(cur) > len(best):
            best = cur
    return best

print(longest_unique("abcabcbb"))
print(longest_unique("pwwkew"))
