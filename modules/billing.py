from classes.order import Order
from modules.customer_manager import add_customer
from utils.file_handler import save_data


def place_order(menu, orders, customers):

    name = input("\nEnter customer name: ")

    phone = input("Enter phone number: ")

    add_customer(customers, name, phone)

    order = Order(name)

    while True:

        print("\nSelect an item from the menu:")

        all_items = {}

        count = 1

        for category, items in menu.items():

            print("\n---", category, "---")

            for item, price in items.items():

                print(count, ".", item, "- Rs.", price)

                all_items[str(count)] = (item, price)

                count += 1

        choice = input("\nEnter item number: ")

        if choice in all_items:

            item, price = all_items[choice]

            quantity = int(input("Enter quantity: "))

            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue

            order.add_item(item, quantity, price)

            print(item, "added to your order!")

        else:

            print("Invalid item selection.")

        another = input("\nWould you like to add another item? (yes/no): ").lower()

        if another == "no":
            break

    if not order.items:

        print("No items were ordered.")

        return

    print("\n========== YOUR BILL ==========")

    order.display_order()

    print("\nFinal Amount: Rs.", order.subtotal)

    orders.append({
        "customer": name,
        "phone": phone,
        "items": order.items,
        "total": order.subtotal
    })

    save_data("orders.json", orders)

    print("\nThank you for visiting Brew & Bean!")


def order_history(orders):

    print("\n========== ORDER HISTORY ==========")

    if not orders:
        print("No orders found.")
        return

    for order in orders:

        print("\nCustomer:", order["customer"])

        for item in order["items"]:

            print(
                item["item"],
                "x", item["quantity"],
                "- Rs.", item["total"]
            )

        print("Total: Rs.", order["total"])

        print("-----------------------------------")