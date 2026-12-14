
class Order:

    def __init__(self, customer_name):
        self.customer_name = customer_name
        self.items = []
        self.subtotal = 0

    def add_item(self, item, quantity, price):

        total = quantity * price

        self.items.append({
            "item": item,
            "quantity": quantity,
            "price": price,
            "total": total
        })

        self.subtotal = self.subtotal + total

    def display_order(self):

        print("\n========== ORDER DETAILS ==========")
        print("Customer:", self.customer_name)

        for item in self.items:
            print(
                item["item"],
                "x", item["quantity"],
                "= Rs.", item["total"]
            )

        print("-----------------------------------")
        print("Subtotal: Rs.", self.subtotal)

    def __add__(self, other):
        return self.subtotal + other.subtotal
