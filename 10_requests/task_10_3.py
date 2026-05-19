# Задача 10.3. Rate-limit з повторами.
# Зробіть 100 запитів, не більше 10 за секунду (sleep 0.1 між ними).
# При відповіді 429 або 5xx — повторіть із збільшенням затримки (1, 2, 4 с).

import requests
import time

def fetch(url):
    for delay in [1, 2, 4]:
        r = requests.get(url, timeout=10)
        if r.status_code == 200:
            return r
        if r.status_code == 429 or r.status_code >= 500:
            time.sleep(delay)
    r.raise_for_status()

ok = fail = 0
for i in range(100):
    try:
        fetch("https://httpbin.org/get")
        ok += 1
    except Exception:
        fail += 1
    time.sleep(0.1)

print(f"ok={ok} fail={fail}")
