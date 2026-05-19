# Задача 8.1. Читач JSON Lines.
# Прочитайте orders.jsonl рядок за рядком і поверніть середню ціну
# тільки серед записів зі статусом "completed".
#
# orders.jsonl:
# {"id": 1, "status": "completed", "price": 100}
# {"id": 2, "status": "pending",   "price": 50}
# {"id": 3, "status": "completed", "price": 200}
# {"id": 4, "status": "completed", "price": 150}

import json

def avg_completed(path):
    prices = []
    with open(path) as f:
        for line in f:
            row = json.loads(line.strip())
            if row["status"] == "completed":
                prices.append(row["price"])
    return sum(prices) / len(prices)

print(avg_completed("orders.jsonl"))
