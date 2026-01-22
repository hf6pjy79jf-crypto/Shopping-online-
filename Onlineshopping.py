# ============================================
# ONLINE SHOPPING SYSTEM
# Name: Uwaya Joel
# Matric Number: 24/13701
# Course: SEN 201
# Project Topic: Shopping Online
# ============================================

# Display welcome message
print("====================================")
print("   WELCOME TO ONLINE SHOPPING SYSTEM ")
print("====================================")

# Dictionary to store products and their prices
products = {
    "Shoes": 15000,
    "Bag": 10000,
    "Shirt": 7000,
    "Trouser": 9000,
    "Wristwatch": 12000,
    "Cap": 3000
}

# Dictionary to store items selected by the user
cart = {}

# Display available products
print("\nAvailable Products:")
print("-------------------")
for product, price in products.items():
    print(product, " - ₦", price)

# Initialize total cost
total_cost = 0

# Start shopping loop
while True:
    print("\nOptions:")
    print("1. Buy a product")
    print("2. View cart")
    print("3. Checkout")

    option = input("Select an option (1, 2, or 3): ")

    # Option 1: Buy a product
    if option == "1":
        choice = input("Enter product name to buy: ")

        if choice in products:
            quantity = int(input("Enter quantity: "))

            # Add to cart
            if choice in cart:
                cart[choice] += quantity
            else:
                cart[choice] = quantity

            cost = products[choice] * quantity
            total_cost += cost

            print(quantity, choice, "added to cart.")
            print("Cost: ₦", cost)
        else:
            print("Product not available.")

    # Option 2: View cart
    elif option == "2":
        if not cart:
            print("Your cart is empty.")
        else:
            print("\nItems in your cart:")
            print("-------------------")
            for item, qty in cart.items():
                print(item, "Quantity:", qty, "Price per item: ₦", products[item])

    # Option 3: Checkout
    elif option == "3":
        break

    else:
        print("Invalid option. Please try again.")

# Display final receipt
print("\n====================================")
print("              RECEIPT               ")
print("====================================")

if not cart:
    print("No items purchased.")
else:
    for item, qty in cart.items():
        item_total = products[item] * qty
        print(item, "x", qty, "=", "₦", item_total)

print("------------------------------------")
print("Total Amount to Pay: ₦", total_cost)
print("====================================")
print("Thank you for shopping with us!")
print("Please come again.")
