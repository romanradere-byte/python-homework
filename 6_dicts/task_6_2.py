# Задача 6.2. Групування за полем.
# Дано список словників. Згрупуйте їх за заданим ключем.

def group_by(records, field):
    res = {}
    for r in records:
        key = r[field]
        if key not in res:
            res[key] = []
        res[key].append(r)
    return res

people = [
    {"city": "Kyiv", "name": "Anna"},
    {"city": "Lviv", "name": "Bob"},
    {"city": "Kyiv", "name": "Carol"},
]
g = group_by(people, "city")
for city, members in g.items():
    print(city, [p["name"] for p in members])
