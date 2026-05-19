# Задача 6.3. Глибоке злиття словників.
# merge_deep(a, b): об'єднує два словники. При конфлікті перемагає b.
# Якщо обидва значення — словники, зливає їх рекурсивно.

def deep_merge(a, b):
    res = dict(a)
    for k, v in b.items():
        if k in res and isinstance(res[k], dict) and isinstance(v, dict):
            res[k] = deep_merge(res[k], v)
        else:
            res[k] = v
    return res

a = {"x": 1, "nested": {"a": 1, "b": 2}}
b = {"y": 2, "nested": {"b": 99, "c": 3}}
print(deep_merge(a, b))
