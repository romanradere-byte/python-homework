# Задача 14.3. Re-raise з контекстом.
# parse_age(s): якщо рядок не число — кидає InvalidInput із причиною ValueError.
# У трейсбеці видно обидва винятки ("The above exception was the direct cause...").

class InvalidInput(Exception):
    pass

def parse_age(s):
    try:
        return int(s)
    except ValueError as err:
        raise InvalidInput(f"age must be a number, got {s!r}") from err

print(parse_age("25"))
try:
    print(parse_age("abc"))
except InvalidInput as e:
    print(e)
