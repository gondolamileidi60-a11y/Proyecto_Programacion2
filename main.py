from user_manager import UserManager
from product import Product
from cart import Cart
from store import store_menu   # si lo ponen en un archivo store.py

def main():
    user_manager = UserManager()

    products = [
        Product(1, "Laptop", 500),
        Product(2, "Mouse", 10),
        Product(3, "Keyboard", 20),
        Product(4, "USB 32GB", 5)
    ]

    while True:
        print("\n--- MAIN MENU ---")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        option = input("Choose an option: ")

        if option == "1":
            fn = input("First name: ")
            ln = input("Last name: ")
            email = input("Email: ")
            password = input("Password: ")

            if user_manager.register_user(fn, ln, email, password):
                print("User registered!")
            else:
                print("Email already registered!")

        elif option == "2":
            email = input("Email: ")
            password = input("Password: ")
            user = user_manager.login(email, password)
            if user:
                print(f"Welcome {user.first_name}!")
                store_menu(user, products)
            else:
                print("Invalid credentials.")

        elif option == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")

main()
