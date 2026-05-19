# Задача 17.2. Власний context manager — таймер (через клас).
# Клас Timer з __enter__ і __exit__ вимірює час виконання блоку with.

import time

class Timer:
    def __enter__(self):
        self._start = time.perf_counter()
        self.elapsed = 0.0
        return self

    def __exit__(self, *args):
        self.elapsed = time.perf_counter() - self._start

with Timer() as t:
    time.sleep(0.05)
    _ = sum(range(500_000))

print(f"{t.elapsed:.4f}s")
