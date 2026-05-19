# Задача 17.3. @contextmanager декоратор.
# Те саме що 17.2, але через contextlib.contextmanager замість класу.
# Код до yield = __enter__, код після yield = __exit__.

import time
from contextlib import contextmanager

@contextmanager
def timer():
    start = time.perf_counter()
    t = {"elapsed": 0.0}
    try:
        yield t
    finally:
        t["elapsed"] = time.perf_counter() - start

with timer() as t:
    time.sleep(0.05)

print(f"{t['elapsed']:.4f}s")
