# Задача 8.3. Diff двох JSON-словників.
# Поверніть список змін: ("added", key, val), ("removed", key, val),
# ("changed", key, old, new).

def json_diff(a, b):
    changes = []
    for k in sorted(set(a) | set(b)):
        if k not in a:
            changes.append(("added", k, b[k]))
        elif k not in b:
            changes.append(("removed", k, a[k]))
        elif a[k] != b[k]:
            changes.append(("changed", k, a[k], b[k]))
    return changes

a = {"name": "Anna", "age": 25, "city": "Kyiv"}
b = {"name": "Anna", "age": 26, "email": "a@x.com"}
for x in json_diff(a, b):
    print(x)
