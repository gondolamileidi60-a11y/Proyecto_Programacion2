from product import Product
from cart import Cart

class Store:
    def __init__(self, products):
        self.products = products
        self.cart = Cart()

def store_menu(user, products):
    cart = Cart()

    while True:
        print("\n--- STORE MENU ---")
        print("1. Show products")
        print("2. Add product to cart")
        print("3. View cart")
        print("4. Clear cart")
        print("5. Logout")

        option = input("Choose an option: ")

        if option == "1":
            print("\n--- AVAILABLE PRODUCTS ---")
            for p in products:
                print(f"{p.id}. {p.name} - ${p.price}")

        elif option == "2":
            product_id = int(input("Enter product ID: "))
            selected = None
            for p in products:
                if p.id == product_id:
                    selected = p

            if selected:
                cart.add_product(selected)
                print("Product added to cart!")
            else:
                print("Invalid product ID")

        elif option == "3":
            cart.show_cart()

        elif option == "4":
            cart.items = []
            print("Cart cleared!")

        elif option == "5":
            print("Logging out...")
            break

        else:
            print("Invalid option")
