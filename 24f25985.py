
# ANSI colour codes for improving terminal appearance
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RED = "\033[91m"
RESET = "\033[0m"

# Store the available HuQQabaz menu items and their sample prices
menu = {
    "1": ("Chicken Mandi", 2.500),
    "2": ("Chicken Biryani", 1.800),
    "3": ("Mutton Biryani", 1.900),
    "4": ("Pepperoni Pizza", 2.200),
    "5": ("Chicken Noodles", 1.700)
}

# Initialise the total order amount
total = 0.0

# Repeat the ordering process until the customer finishes
while True:

    # Display the restaurant menu with improved formatting
    print("\n" + CYAN + "=" * 40 + RESET)
    print(YELLOW + "       HuQQabaz Restaurant Menu" + RESET)
    print(CYAN + "=" * 40 + RESET)

    for number, item in menu.items():
        print(f"{number}. {item[0]:<20} {item[1]:.3f} OMR")

    print("-" * 40)
    print("0. Finish order")
    print(CYAN + "=" * 40 + RESET)

    # Ask the customer to select a menu item
    choice = input("Select a menu item: ")

    # Stop ordering when the customer enters 0
    if choice == "0":
        break

    # Validate the selected menu item
    if choice not in menu:
        print(RED + "Invalid menu selection. Try again." + RESET)
        continue

    # Ask the customer to enter the item quantity
    quantity_text = input("Enter quantity: ")

    # Validate the entered quantity
    try:
        quantity = int(quantity_text)

        # Ensure that the quantity is greater than zero
        if quantity <= 0:
            print(RED + "Invalid quantity. Please enter a positive whole number." + RESET)
            continue

    except ValueError:
        print(RED + "Invalid quantity. Please enter a positive whole number." + RESET)
        continue

    # Retrieve the selected item's name and price
    name, price = menu[choice]

    # Calculate the item subtotal and update the order total
    item_total = price * quantity
    total += item_total

    # Display the selected item and its subtotal
    print(GREEN + "Added: " + name + RESET)
    print(GREEN + "Item subtotal: " + format(item_total, ".3f") + " OMR" + RESET)

# Display the final bill or an empty-order message
print("\n" + CYAN + "=" * 40 + RESET)

if total > 0:
    print(YELLOW + "             ORDER SUMMARY" + RESET)
    print(CYAN + "=" * 40 + RESET)
    print(GREEN + f"Final bill: {total:.3f} OMR" + RESET)
    print("Thank you for ordering at HuQQabaz!")
else:
    print(RED + "No items were added to your order." + RESET)
    print("Thank you for visiting HuQQabaz!")

print(CYAN + "=" * 40 + RESET)
