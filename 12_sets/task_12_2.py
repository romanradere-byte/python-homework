# Задача 12.2. Підмножина без оператора <=.
# Перевірте чи s1 ⊆ s2 без використання s1 <= s2 чи s1.issubset(s2).

def is_subset(s1, s2):
    for x in s1:
        if x not in s2:
            return False
    return True

print(is_subset({1, 2}, {1, 2, 3}))
print(is_subset({1, 4}, {1, 2, 3}))
