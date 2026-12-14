
class MenuItem:

    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def display(self):
        return self.name.title() + " - Rs. " + str(self.price)


class SpecialMenuItem(MenuItem):

    def __init__(self, name, price, category, offer):
        super().__init__(name, price, category)
        self.offer = offer

    def display(self):
        return super().display() + " - " + self.offer
