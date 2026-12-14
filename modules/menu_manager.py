from utils.file_handler import save_data


def display_menu(menu):

    print("\n========== BREW & BEAN MENU ==========")

    for category, items in menu.items():

        print("\n---", category.upper(), "---")

        for name, price in items.items():

            print(name, "- Rs.", price)

    print("======================================")


def add_item(menu):

    category = input("Enter category: ").title()

    name = input("Enter item name: ").title()

    price = float(input("Enter item price: "))

    if category not in menu:
        menu[category] = {}

    menu[category][name] = price

    save_data("menu.json", menu)

    print("Item added successfully!")


def update_item(menu):

    name = input("Enter item name to update: ").title()

    for category, items in menu.items():

        if name in items:

            price = float(input("Enter new price: "))

            items[name] = price

            save_data("menu.json", menu)

            print("Price updated successfully!")

            return

    print("Item not found.")


def remove_item(menu):

    name = input("Enter item name to remove: ").title()

    for category, items in menu.items():

        if name in items:

            del items[name]

            save_data("menu.json", menu)

            print("Item removed successfully!")

            return

    print("Item not found.")