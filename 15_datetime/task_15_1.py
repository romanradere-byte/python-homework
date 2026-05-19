# Задача 15.1. Скільки тобі повних років.
# Користувач вводить дату народження YYYY-MM-DD. Виведіть кількість повних років.

from datetime import date

def full_years(s):
    y, m, d = map(int, s.split("-"))
    birth = date(y, m, d)
    today = date.today()
    years = today.year - birth.year
    if (today.month, today.day) < (birth.month, birth.day):
        years -= 1
    return years

print(full_years("2000-03-15"))
print(full_years("1990-01-01"))
