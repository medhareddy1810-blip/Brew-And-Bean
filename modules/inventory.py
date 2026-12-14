from utils.file_handler import save_data


def display_inventory(inventory):

    print("\n========== INVENTORY ==========")

    for item, quantity in inventory.items():

        print(item.title(), "-", quantity)


def add_stock(inventory):

    item = input("Enter ingredient name: ").lower()

    quantity = int(input("Enter quantity to add: "))

    if quantity <= 0:
        print("Quantity must be greater than zero.")
        return

    if item in inventory:

        inventory[item] = inventory[item] + quantity

    else:

        inventory[item] = quantity

    save_data("inventory.json", inventory)

    print("Stock updated successfully!")


def check_stock(inventory):

    print("\n========== LOW STOCK ALERT ==========")

    found = False

    for item, quantity in inventory.items():

        if quantity < 5:

            print(item.title(), "- Only", quantity, "left!")

            found = True

    if not found:
        print("All ingredients have sufficient stock.")