class Cart:
    def __init__(self):
        self._items = []

    def add(self, name):
        self._items.append(name)

    def get_items(self):
        return list(self._items)


if __name__ == "__main__":
    cart = Cart()
    cart.add("Ноутбук")
    cart.add("Мишка")
    print("Товари у кошику:", cart.get_items())
