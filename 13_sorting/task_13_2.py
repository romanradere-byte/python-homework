# Задача 13.2. Сортування за кількома полями.
# Відсортуйте людей: спочатку за віком (зростання), при рівному — за іменем
# (зростання), при рівному — за стажем (спадання).

people = [
    {"name": "Anna",  "age": 30, "years_experience": 5},
    {"name": "Bob",   "age": 25, "years_experience": 3},
    {"name": "Carol", "age": 30, "years_experience": 8},
    {"name": "Anna",  "age": 30, "years_experience": 2},
]

res = sorted(people, key=lambda p: (p["age"], p["name"], -p["years_experience"]))
for p in res:
    print(p)
