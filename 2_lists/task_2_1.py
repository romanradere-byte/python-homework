# Задача 2.1. Сума двох чисел.
# Дано список чисел і ціль. Поверніть індекси двох чисел, що дають у сумі ціль.

def two_sum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i

print(two_sum([2, 7, 11, 15], 9))
print(two_sum([3, 2, 4], 6))
