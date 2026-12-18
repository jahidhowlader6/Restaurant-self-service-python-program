
#this file sets up the menu items and the menu list


class MenuItem:                                         #single item info
    def __init__(self, id, name, category, price):
        self.id = id
        self.name = name
        self.category = category                            
        self.price = price

    def show_price(self):
        return f"${self.price:.2f}"

    def print_item(self):
        print(str(self.id) + ". " + self.name + " (" + self.category + ") - " + self.show_price())

    def is_over(self, amount):
        if self.price > amount:
            return True
        return False

    def same_category(self, cat):
        return self.category.lower() == cat.lower()


class Menu:                                              #holds all items
    def __init__(self):
        self.items = []
        self.add_starter_food()

    def add_starter_food(self):                             #menu items
    
        self.items.append(MenuItem(1, "Big Mac", "Burgers", 5.99))
        self.items.append(MenuItem(2, "McChicken", "Burgers", 4.79))
        self.items.append(MenuItem(3, "Fries", "Sides", 2.49))
        self.items.append(MenuItem(4, "McNuggets 6pc", "Sides", 4.99))
        self.items.append(MenuItem(5, "Coca-Cola", "Drinks", 1.99))
        self.items.append(MenuItem(6, "Apple Pie", "Dessert", 1.59))

    def show_menu(self):
        print("\n--- MENU ---")
        for x in self.items:
            x.print_item()

    def get_by_id(self, item_id):
        for item in self.items:
            if item.id == item_id:
                return item
        return None

    def total_items(self):
        return len(self.items)