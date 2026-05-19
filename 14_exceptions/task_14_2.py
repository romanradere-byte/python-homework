# Задача 14.2. Безпечне читання JSON.
# safe_read_json(path): FileNotFoundError → {}, JSONDecodeError → None,
# успіх → словник. У finally завжди друкує "done".
#
# config.json:  {"debug": true, "port": 8080, "db": "postgres"}
# broken.json:  {broken json here

import json

def safe_read_json(path):
    try:
        with open(path) as f:
            parsed = json.load(f)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError as e:
        print(f"parse error: {e}")
        return None
    else:
        return parsed
    finally:
        print("done")

print(safe_read_json("missing.json"))
print(safe_read_json("broken.json"))
print(safe_read_json("config.json"))
