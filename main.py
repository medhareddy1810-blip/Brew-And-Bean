from classes.cafe import Cafe

from utils.file_handler import load_data

from modules.menu_manager import (
    display_menu,
    add_item,
    update_item,
    remove_item
)

from modules.billing import (
    place_order,
    order_history
)

from modules.customer_manager import display_customers

from modules.inventory import (
    display_inventory,
    add_stock,
    check_stock
)

from modules.analytics import sales_analysis

from modules.reports import customer_report


# Load saved data

menu = load_data("menu.json", {})
orders = load_data("orders.json", [])
customers = load_data("customers.json", [])
inventory = load_data("inventory.json", {})


# Create cafe

cafe = Cafe("BREW & BEAN")

cafe.welcome()


# Main Menu

while True:

    print("\n========== MAIN MENU ==========")

    print("1. View Cafe Menu")
    print("2. Place an Order")
    print("3. Manage Menu")
    print("4. Manage Inventory")
    print("5. View Order History")
    print("6. Sales Report")
    print("7. Customer Details")
    print("8. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        display_menu(menu)

    elif choice == "2":

        place_order(menu, orders, customers)

    elif choice == "3":

        print("\n========== MANAGE MENU ==========")

        print("1. Add Menu Item")
        print("2. Update Menu Item")
        print("3. Remove Menu Item")

        option = input("\nEnter your choice: ")

        if option == "1":
            add_item(menu)

        elif option == "2":
            update_item(menu)

        elif option == "3":
            remove_item(menu)

        else:
            print("Invalid choice.")

    elif choice == "4":

        print("\n========== MANAGE INVENTORY ==========")

        print("1. View Inventory")
        print("2. Add Stock")
        print("3. Check Low Stock")

        option = input("\nEnter your choice: ")

        if option == "1":
            display_inventory(inventory)

        elif option == "2":
            add_stock(inventory)

        elif option == "3":
            check_stock(inventory)

        else:
            print("Invalid choice.")

    elif choice == "5":

        order_history(orders)

    elif choice == "6":

        sales_analysis(orders)

        customer_report(customers, orders)

    elif choice == "7":

        display_customers(customers)

    elif choice == "8":

        print("\nThank you for visiting Brew & Bean!")
        print("Have a wonderful day!")

        break

    else:

        print("Invalid choice. Please try again.")