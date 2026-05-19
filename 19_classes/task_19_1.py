# Задача 19.1. Кошик покупок.
# Клас ShoppingCart з методами add(name, price, qty), remove(name),
# total() і __str__().

class ShoppingCart:
    def __init__(self):
        self.items = []

    def add(self, name, price, qty=1):
        for e in self.items:
            if e["name"] == name:
                e["qty"] += qty
                return
        self.items.append({"name": name, "price": price, "qty": qty})

    def remove(self, name):
        self.items = [e for e in self.items if e["name"] != name]

    def total(self):
        t = 0
        for e in self.items:
            t += e["price"] * e["qty"]
        return t

    def __str__(self):
        if not self.items:
            return "Cart is empty"
        parts = [f"{e['name']} x{e['qty']} ({e['price'] * e['qty']:.1f})" for e in self.items]
        return f"Cart: {', '.join(parts)} | Total: {self.total():.1f}"

cart = ShoppingCart()
cart.add("apple", 5.0, 3)
cart.add("bread", 25.0)
print(cart.total())
print(cart)
cart.remove("apple")
print(cart.total())
