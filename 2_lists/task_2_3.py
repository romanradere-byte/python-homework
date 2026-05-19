# Задача 2.3. Розгортання вкладеного списку.
# Зробіть з вкладеного списку будь-якої глибини плоский список.

def flatten(lst):
    res = []
    for el in lst:
        if isinstance(el, list):
            for x in flatten(el):
                res.append(x)
        else:
            res.append(el)
    return res

print(flatten([1, [2, [3, [4]]]]))
print(flatten([[1, 2], [3, [4, 5]]]))
