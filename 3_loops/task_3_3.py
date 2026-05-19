# Задача 3.3. Решта в кавоматі.
# Дано ціну і суму що вкинув користувач.
# Видайте решту мінімальною кількістю монет номіналу 1, 2, 5, 10.

def make_change(price, paid):
    change = paid - price
    res = {}
    for coin in [10, 5, 2, 1]:
        if change >= coin:
            res[coin] = change // coin
            change = change % coin
    return res

print(make_change(7, 10))
print(make_change(3, 10))
