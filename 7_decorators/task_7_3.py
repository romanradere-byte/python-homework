# Задача 7.3. Декоратор з повторами.
# @retry(times, delay): якщо функція кинула виняток — повторює до times разів
# із затримкою delay секунд. Якщо всі спроби невдалі — кидає останній виняток.

import time
import random

def retry(times=3, delay=1):
    def decorator(fn):
        def wrapper(*args, **kwargs):
            last = None
            for i in range(times):
                try:
                    return fn(*args, **kwargs)
                except Exception as e:
                    last = e
                    time.sleep(delay)
            raise last
        return wrapper
    return decorator

@retry(times=3, delay=0.05)
def unstable():
    if random.random() < 0.6:
        raise RuntimeError("fail")
    return "ok"

random.seed(1)
try:
    print(unstable())
except RuntimeError as e:
    print(f"failed: {e}")
