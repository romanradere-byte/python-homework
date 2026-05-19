# Задача 7.2. Композиція функцій.
# compose(f, g, h) повертає функцію яка робить f(g(h(x))).

def compose(*fns):
    def run(x):
        for fn in reversed(fns):
            x = fn(x)
        return x
    return run

f = compose(lambda x: x + 1, lambda x: x * 2, lambda x: x * x)
print(f(3))
