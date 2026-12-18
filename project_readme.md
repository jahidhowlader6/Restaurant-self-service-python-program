# Self-Service Restaurant Kiosk

A simple Python program that works like a fast-food self-service ordering screen in the terminal. You can pick Dine-In or Takeaway, browse the menu, add or remove items, check your total, and save finished orders to a text file.

I made this for my B100 Introduction to Computer Programming with Python project.

## How to Run It

You just need Python 3 installed.

1. Download or clone this repository into a folder on your computer.
2. Open a terminal inside that folder.
3. Run:
   ```bash
   python main.py
   ```
   (If `python` doesn't work on your computer, try `python3 main.py`.)

No extra libraries are needed. When you finish an order, the program automatically creates `orders.txt` in the same folder to keep track of past orders.

## Example Usage

```text
1 = Dine-In
2 = Takeaway
Pick 1 or 2: 1

=== KIOSK ===
1. See menu
2. Add food
3. Remove food
4. See current order
5. Checkout
6. See saved orders
7. Quit
Choice: 2
Item number: 1
How many: 2
Added!

Choice: 5
Order type: Dine-In
2 x Big Mac = $11.98
Total: $11.98
Saved order to orders.txt
Order done! Next customer:
```

## Main Features

* Choose between Dine-In and Takeaway
* View the menu with item numbers, categories, and prices
* Add food items (if you add the same item again, it updates the quantity instead of making a duplicate line)
* Remove items from your cart by ID
* View your current order and total price
* Save completed orders to `orders.txt` and view past orders later
* Basic error handling so typing letters instead of numbers (or checking history before any order is saved) doesn't crash the program

## Files

* `menu.py` - sets up the `MenuItem` and `Menu` classes and holds the starter food list
* `order.py` - has the `OrderItem` and `Order` classes for managing the cart and calculating totals
* `kiosk.py` - contains the `Kiosk` class that connects everything and handles reading/writing `orders.txt`
* `main.py` - runs the menu screen and main loop