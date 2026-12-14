store = {
    "banana" : 120,
    "apple" : 80,
    "orange" : 100,
    "grapes" : 150,
    "mango" : 200
} 


cart = {}

def view_items():

    print("\n Available items!")
    print(20 * "-")
    
    for item, price in store.items():
        print(f"{item.title()} : Rs.{price}")



def add_items():

    item = input("Enter item name: ").lower()

    if item not in store:
        print("Item not available!")
        return
    
    quantity = int(input("Enter quantity :"))

    if quantity <= 0:
        print("Invalid quantity!")
        return
    
    if item in cart:
        cart[item] += quantity
    else:
        cart[item] = quantity 

    print(f"{quantity} {item.title()} added successfully!")  


def remove_items():

    item = input("Enter item name to remove:").lower()

    if item not in cart:
        print("Item not found!")
        return
    
    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Invalid quantity!")
        return
    
    if quantity >= cart[item]:
        
        del cart[item]
        print(f"{item.title()} removed from cart.")

    else:
        cart[item] -= quantity
        print(f"{quantity} {item} removed from cart.")


def view_cart():
   
   if not cart:
       print("Your cart is empty")
       return

   print("\n-----YOUR CART-----")
   
   total = 0

   for item, quantity in cart.items():

       subtotal = store[item] * quantity
       total += subtotal

       print(f"{item.title()} x {quantity} = Rs.{subtotal}")

   print("-" * 25)
   print(f"Running total: Rs.{total} ")


def checkout():

    if not cart:
        print("Your cart is empty") 
        return
        
    print("----RECEIPT----")

    total = 0
    total_items = 0

    for item, quantity in cart.items():
        subtotal = store[item] * quantity

        total += subtotal
        total_items += quantity

        print(f"{item.title():10} x {quantity:<3} = {subtotal}")

    print("_" * 30)
    print(f"Total Items : {total_items}")
    print(f"Grand Total : Rs.{total}")
    print("=" * 30)
    print("THANK YOU FOR SHOPPING")
                
while True:

    print("\n-------WELCOME TO THE SHOPPING CART-------")
    print("1. View store items")
    print("2. Add items")
    print("3. Remove items")
    print("4. View cart")
    print("5. Checkout")
    print("6. Exit")

    choice = input("Enter your choice")

    if choice == "1":
        view_items()

    elif choice == "2":
        add_items()

    elif choice == "3":
        remove_items()

    elif choice == "4":
        view_cart()

    elif choice == "5":
        checkout()
        break

    elif choice == "6":
        exit()
        break

    else:
        print("Invalid choice! Try again.")        