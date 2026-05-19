# Задача 2.2. Поворот списку.
# Зсуньте список на k позицій вправо — останні k елементів стають першими.

def rotate(lst, k):
    n = len(lst)
    if n == 0:
        return lst
    k = k % n
    return lst[-k:] + lst[:-k]

print(rotate([1, 2, 3, 4, 5], 2))
print(rotate([1, 2, 3], 1))
