class Store:
    def _init_(self, products):
        self.products = products

    def show_products(self):
        print("\n--- AVAILABLE PRODUCTS ---")
        for p in self.products:
            print(f"{p.id}. {p.name} - ${p.price}")

    def get_product(self, product_id):
        for p in self.products:
            if p.id == product_id:
                return p
        return None