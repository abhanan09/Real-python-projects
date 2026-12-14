# Store items with prices
store = {"apple": 100, "banana": 60, "milk": 250, "bread": 120, "eggs": 300}

# Empty shopping cart
cart = {}

# Main Program
while True:
    print("\n===== SHOPPING CART =====")
    print("1. View Store Items")
    print("2. Add Item")
    print("3. Remove Item")
    print("4. View Cart")
    print("5. Checkout")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # -----------------------------
    # View Store Items
    # -----------------------------
    if choice == "1":
        print("\nAvailable Items")
        print("-" * 25)

        for item, price in store.items():
            print(f"{item.title()} : Rs.{price}")

    # -----------------------------
    # Add Item
    # -----------------------------
    elif choice == "2":
        item = input("Enter item name: ").lower()

        if item in store:
            quantity = int(input("Enter quantity: "))

            if quantity > 0:
                if item in cart:
                    cart[item] += quantity
                else:
                    cart[item] = quantity

                print(f"{quantity} {item.title()} added successfully.")

            else:
                print("Quantity must be greater than zero.")

        else:
            print("Item not available.")

    # -----------------------------
    # Remove Item
    # -----------------------------
    elif choice == "3":
        item = input("Enter item name to remove: ").lower()

        if item in cart:
            quantity = int(input("Enter quantity to remove: "))

            if quantity > 0:
                if quantity >= cart[item]:
                    del cart[item]

                    print(f"{item.title()} removed from cart.")

                else:
                    cart[item] -= quantity

                    print(f"{quantity} {item.title()} removed.")

            else:
                print("Invalid quantity.")

        else:
            print("Item not found in cart.")

    # -----------------------------
    # View Cart
    # -----------------------------
    elif choice == "4":
        if not cart:
            print("\nYour cart is empty.")

        else:
            print("\nYour Cart")
            print("-" * 30)

            total = 0

            for item, quantity in cart.items():
                subtotal = store[item] * quantity

                total += subtotal

                print(f"{item.title():10} x {quantity:<3} Rs.{subtotal}")

            print("-" * 30)
            print(f"Running Total : Rs.{total}")

    # -----------------------------
    # Checkout
    # -----------------------------
    elif choice == "5":
        if not cart:
            print("Your cart is empty.")

        else:
            print("\n========== RECEIPT ==========")

            total = 0
            total_items = 0

            for item, quantity in cart.items():
                subtotal = store[item] * quantity

                total += subtotal
                total_items += quantity

                print(f"{item.title():10} x {quantity:<3} Rs.{subtotal}")

            print("-" * 30)
            print(f"Total Items : {total_items}")
            print(f"Grand Total : Rs.{total}")
            print("=" * 30)
            print("Thank you for shopping!")

        break

    # -----------------------------
    # Exit
    # -----------------------------
    elif choice == "6":
        print("Program closed.")
        break

    # -----------------------------
    # Invalid Choice
    # -----------------------------
    else:
        print("Invalid choice. Please try again.")
