# Задача 12.3. LRU-set.
# Клас LRUSet(capacity): множина з обмеженою місткістю.
# При переповненні видаляє елемент до якого найдовше не зверталися.

from collections import OrderedDict

class LRUSet:
    def __init__(self, capacity):
        self.cap = capacity
        self._data = OrderedDict()

    def add(self, val):
        if val in self._data:
            self._data.move_to_end(val)
        else:
            self._data[val] = True
            if len(self._data) > self.cap:
                self._data.popitem(last=False)

    def __contains__(self, val):
        if val in self._data:
            self._data.move_to_end(val)
            return True
        return False

    def __repr__(self):
        return f"LRUSet({list(self._data)})"

s = LRUSet(3)
s.add("a"); s.add("b"); s.add("c")
_ = "a" in s
s.add("d")
print(s)
print("b" in s)
