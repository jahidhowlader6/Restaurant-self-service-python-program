from menu import Menu
from order import Order

#this file runs the kiosk steops and saves/reads orders

class Kiosk:                                     #main kiosk controller
    def __init__(self, filename="orders.txt"):
        self.menu = Menu()
        self.filename = filename
        self.order = None

    def ask_order_type(self):                  #dine-in or takeaway
        while True:
            print("\n1 = Dine-In")
            print("2 = Takeaway")
            ans = input("Pick 1 or 2: ").strip()
            if ans == "1":
                self.order = Order("Dine-In")
                break
            elif ans == "2":
                self.order = Order("Takeaway")
                break
            else:
                print("Wrong input, try again.")

    def add_item_flow(self):            #input + error check for adding food
        self.menu.show_menu()
        try:
            item_id = int(input("Item number: ").strip())
            qty = int(input("How many: ").strip())

            if qty <= 0:
                print("Needs to be at least 1.")
                return

            found = self.menu.get_by_id(item_id)
            if found is None:
                print("No item with that number.")
            else:
                self.order.add_to_cart(found, qty)
                print("Added!")
        except ValueError:
            print("Please type a number.")

    def save_order(self):                   #write order to file
        line = f"{self.order.order_type} | items: {len(self.order.cart)} | total: ${self.order.get_total():.2f}\n"
        try:
            f = open(self.filename, "a", encoding="utf-8")
            f.write(line)
            f.close()
            print("Saved order to", self.filename)
        except OSError as e:
            print("File error:", e)

    def show_history(self):                 #read saved orders from file
        print("\n--- SAVED ORDERS ---")
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                data = f.read().strip()
                if data == "":
                    print("Nothing saved yet.")
                else:
                    print(data)
        except FileNotFoundError:
            print("No orders file yet.")