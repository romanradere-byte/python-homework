# Задача 15.2. Парсинг рядка в дату.
# Розпізнайте дату у форматах YYYY-MM-DD, DD/MM/YYYY, "Month DD, YYYY".

from datetime import datetime

formats = ["%Y-%m-%d", "%d/%m/%Y", "%B %d, %Y", "%d.%m.%Y"]

def parse_date(s):
    for fmt in formats:
        try:
            return datetime.strptime(s, fmt)
        except ValueError:
            pass
    raise ValueError(f"unknown format: {s!r}")

print(parse_date("2024-03-15"))
print(parse_date("15/03/2024"))
print(parse_date("March 15, 2024"))
