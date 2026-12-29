menu = {
    "1": ("Chicken Mandi", 2.500),
    "2": ("Chicken Biryani", 1.800),
    "3": ("Mutton Biryani", 1.900),
    "4": ("Pepperoni Pizza", 2.200),
    "5": ("Chicken Noodles", 1.700)
}

total = 0.0

while True:
    print("\nDar Alwan Restaurant Menu")

    for number, item in menu.items():
        print(number, "-", item[0], "-", item[1], "OMR")

    print("0 - Finish order")

    choice = input("Select a menu item: ")

    if choice == "0":
        break

    if choice not in menu:
        print("Invalid menu selection. Try again.")
        continue

    quantity_text = input("Enter quantity: ")

    if not quantity_text.isdigit():
        print("Invalid quantity. Please enter a whole number.")
        continue

    quantity = int(quantity_text)

    if quantity <= 0:
        print("Quantity must be greater than zero.")
        continue

    name, price = menu[choice]

    item_total = price * quantity
    total += item_total

    print("Added:", name)
    print("Item subtotal:", format(item_total, ".3f"), "OMR")

print("\nFinal bill:", format(total, ".3f"), "OMR")