# Задача 13.1. Топ-3 за зарплатою серед IT.
# З усіх співробітників відділу IT виберіть трьох з найбільшою зарплатою.

employees = [
    {"name": "Anna",  "department": "IT",  "salary": 5000},
    {"name": "Bob",   "department": "HR",  "salary": 4000},
    {"name": "Carol", "department": "IT",  "salary": 7000},
    {"name": "Dave",  "department": "IT",  "salary": 6000},
    {"name": "Eve",   "department": "IT",  "salary": 8000},
]

it = [e for e in employees if e["department"] == "IT"]
it.sort(key=lambda e: e["salary"], reverse=True)
print([e["name"] for e in it[:3]])
