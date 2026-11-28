"""Classes working together: a simple online shop (Year 9+ extension).

OrderFacade gives one easy method, place_order(), that uses three
smaller classes behind the scenes. This is called the "facade" pattern.
"""


class Inventory:
    def __init__(self):
        self.stock = {"Laptop": 2, "Mouse": 0}

    def check_stock(self, item):
        print(f"Checking stock for {item}")
        return self.stock.get(item, 0) > 0

    def remove_one(self, item):
        self.stock[item] -= 1


class Payment:
    def process_payment(self, amount):
        print(f"Processing payment of ${amount}")
        return amount > 0


class Notification:
    def send_notification(self, message):
        print(f"Sending notification: {message}")


class OrderFacade:
    def __init__(self):
        self.inventory = Inventory()
        self.payment = Payment()
        self.notification = Notification()

    def place_order(self, item, amount):
        if not self.inventory.check_stock(item):
            print("Item out of stock.")
        elif not self.payment.process_payment(amount):
            print("Payment failed.")
        else:
            self.inventory.remove_one(item)
            self.notification.send_notification(f"Order placed for {item}")
            print("Order processing complete.")


if __name__ == "__main__":
    shop = OrderFacade()
    shop.place_order("Laptop", 1500)
    print()
    shop.place_order("Mouse", 25)
    print()
    shop.place_order("Laptop", 0)
