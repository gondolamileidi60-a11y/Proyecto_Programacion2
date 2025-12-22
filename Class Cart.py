class Cart:
    def _init_(self):
        self.items = []

    def add_product(self, product):
        self.items.append(product)

    def show_cart(self):
        if not self.items:
            print("Cart is empty")
        else:
            print("\n--- CART ---")
            for item in self.items:
                print(f"{item.name} - ${item.price}")