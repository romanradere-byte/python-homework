# Задача 1.2. Стиснення рядка (Run-Length Encoding).
# Напишіть функцію rle_encode(s): замінює повторювані символи на символ+кількість.
# Якщо стиснений рядок не коротший — повертає оригінал.

def rle_encode(s):
    if not s:
        return s
    res = ""
    i = 0
    while i < len(s):
        ch = s[i]
        n = 1
        while i + n < len(s) and s[i + n] == ch:
            n += 1
        res += ch + str(n)
        i += n
    return res if len(res) < len(s) else s

print(rle_encode("aaabbbccca"))
print(rle_encode("abcd"))
