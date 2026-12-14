import pandas as pd


def customer_report(customers, orders):

    if not customers:
        print("No customer data available.")
        return

    customer_data = pd.DataFrame(customers)
    order_data = pd.DataFrame(orders)

    customer_data.to_csv("reports/customers_report.csv", index=False)
    order_data.to_csv("reports/orders_report.csv", index=False)

    print("\nCustomer report saved successfully!")
    print("Order report saved successfully!")