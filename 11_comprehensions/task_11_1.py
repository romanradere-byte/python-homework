# Задача 11.1. Транспонування матриці.
# Зробіть транспонування одним вкладеним list comprehension, без zip.

def transpose(m):
    rows = len(m)
    cols = len(m[0])
    return [[m[i][j] for i in range(rows)] for j in range(cols)]

matrix = [[1, 2, 3], [4, 5, 6]]
for row in transpose(matrix):
    print(row)
