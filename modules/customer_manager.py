
from utils.file_handler import save_data


def add_customer(customers, name, phone):

    customer = {
        "name": name,
        "phone": phone
    }

    customers.append(customer)

    save_data("customers.json", customers)

    print("Customer added successfully!")


def display_customers(customers):

    print("\nCUSTOMER DETAILS")

    for customer in customers:
        print("Name:", customer["name"])
        print("Phone:", customer["phone"])
