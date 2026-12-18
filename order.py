

#this file deals with items in cart and total price of order

class OrderItem:                            #item+quantity in cart
    def __init__(self, item, qty):
        self.item = item
        self.qty = qty

    def line_total(self):
        return self.item.price * self.qty

    def add_more(self, num):
        if num > 0:
            self.qty = self.qty + num

    def take_away(self, num):
        if num > 0 and self.qty - num >= 0:
            self.qty = self.qty - num

    def show_line(self):
        print(f"{self.qty} x {self.item.name} = ${self.line_total():.2f}")


class Order:                                    #full customer order
    def __init__(self, order_type="Dine-In"):
        self.order_type = order_type
        self.cart = []

    def add_to_cart(self, menu_item, qty):      #add or merge qauntity 
        # check if already in cart
        for row in self.cart:
            if row.item.id == menu_item.id:
                row.add_more(qty)
                return

        self.cart.append(OrderItem(menu_item, qty))

    def remove_item(self, item_id):
        for i in range(len(self.cart)):
            if self.cart[i].item.id == item_id:
                removed = self.cart.pop(i)
                return removed.item.name
        return None

    def get_total(self):
        total = 0
        for row in self.cart:
            total += row.line_total()
        return total

    def show_order(self):
        print("\nOrder type:", self.order_type)
        if len(self.cart) == 0:
            print("Cart is empty.")
            return
        for row in self.cart:
            row.show_line()
        print(f"Total: ${self.get_total():.2f}")