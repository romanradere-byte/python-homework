# Задача 8.2. Конфіг із кількох файлів.
# Зчитайте default.json, env.json, override.json і об'єднайте їх глибоким злиттям.
# override має найвищий пріоритет, потім env, потім default.
#
# default.json:  {"debug": false, "db": {"host": "localhost", "port": 5432}, "log_level": "INFO"}
# env.json:      {"db": {"host": "prod-server"}, "log_level": "WARNING"}
# override.json: {"debug": true}

import json
import os

def deep_merge(a, b):
    res = dict(a)
    for k, v in b.items():
        if k in res and isinstance(res[k], dict) and isinstance(v, dict):
            res[k] = deep_merge(res[k], v)
        else:
            res[k] = v
    return res

def load(p):
    if not os.path.exists(p):
        return {}
    with open(p) as f:
        return json.load(f)

cfg = deep_merge(deep_merge(load("default.json"), load("env.json")), load("override.json"))
print(json.dumps(cfg, indent=2))
