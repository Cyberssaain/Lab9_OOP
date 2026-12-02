# ==========================================
# Activity 8 - Exercise 3: Online Shopping Cart System
# Name: Gerald Angelo Q. Cabiles
# ID Number: TUPM-26-1094
# GitHub: Cyberssaain
# Instructor: Engr. Gilfred Allen M. Madrigal
# ==========================================

class Product:
    def __init__(self, product_id, name, price, stock):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = stock


class CartItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity

    def subtotal(self):
        return self.product.price * self.quantity


class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_product(self, product, quantity):
        if quantity <= 0:
            print("Quantity must be greater than 0.")
            return
        if quantity > product.stock:
            print(f"Cannot add {quantity} x {product.name}. Only {product.stock} in stock.")
            return

        product.stock -= quantity
        if product.product_id in self.items:
            self.items[product.product_id].quantity += quantity
        else:
            self.items[product.product_id] = CartItem(product, quantity)
        print(f"Confirmed: Added {quantity} x {product.name} to cart.")

    def remove_product(self, product_id, quantity=None):
        if product_id not in self.items:
            print("Product is not in the cart.")
            return

        item = self.items[product_id]
        if quantity is None or quantity >= item.quantity:
            item.product.stock += item.quantity
            removed_name = item.product.name
            del self.items[product_id]
            print(f"Confirmed: Removed {removed_name} from cart.")
        elif quantity <= 0:
            print("Quantity to remove must be positive.")
        else:
            item.quantity -= quantity
            item.product.stock += quantity
            print(f"Confirmed: Removed {quantity} x {item.product.name} from cart.")

    def total_price(self):
        return sum(item.subtotal() for item in self.items.values())

    def display_cart(self):
        print("\n--- Shopping Cart Contents ---")
        if not self.items:
            print("Your cart is empty.")
            print("Total Price: P0.00")
            return
        for item in self.items.values():
            print(
                f"[{item.product.product_id}] {item.product.name} | "
                f"Qty: {item.quantity} | Price: P{item.product.price:.2f} | "
                f"Subtotal: P{item.subtotal():.2f}"
            )
        print(f"Total Price: P{self.total_price():.2f}")


def show_catalog(catalog):
    print("\n--- Predefined Product List ---")
    for prod in catalog.values():
        print(f"{prod.product_id}. {prod.name} - P{prod.price:.2f} (Stock: {prod.stock})")


def main():
    catalog = {
        1: Product(1, "USB-C Cable", 150.00, 10),
        2: Product(2, "Wireless Mouse", 550.00, 5),
        3: Product(3, "Mechanical Keyboard", 1850.00, 4),
        4: Product(4, "Desk Lamp", 620.00, 6),
    }
    cart = ShoppingCart()

    while True:
        show_catalog(catalog)
        print("\n1. Add Product")
        print("2. Remove Product")
        print("3. View Cart & Total")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            try:
                pid = int(input("Enter product ID to add: ").strip())
                if pid not in catalog:
                    print("Invalid product selection.")
                    continue
                qty = int(input("Enter quantity to add: ").strip())
                cart.add_product(catalog[pid], qty)
            except ValueError:
                print("Invalid input. Please enter valid numbers.")

        elif choice == "2":
            cart.display_cart()
            if cart.items:
                try:
                    pid = int(input("Enter product ID to remove: ").strip())
                    cart.remove_product(pid)
                except ValueError:
                    print("Invalid input. Please enter a valid product ID.")

        elif choice == "3":
            cart.display_cart()

        elif choice == "4":
            cart.display_cart()
            break

        else:
            print("Invalid option. Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()