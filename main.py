from kiosk import Kiosk

#this section shows the user interface and runs the main loop

def print_options():

    print("\n=== KIOSK ===")
    print("1. See menu")
    print("2. Add food")
    print("3. Remove food")
    print("4. See current order")               #user inteface
    print("5. Checkout")
    print("6. See saved orders")
    print("7. Quit")


def main():
    app = Kiosk()
    app.ask_order_type()

    while True:
        print_options()
        op = input("Choice: ").strip()

        if op == "1":
            app.menu.show_menu()
        elif op == "2":
            app.add_item_flow()
        elif op == "3":
            app.order.show_order()
            try:
                rem_id = int(input("ID to remove: ").strip())
                gone = app.order.remove_item(rem_id)                               #main loop for user interface
                if gone:
                    print("Removed", gone)
                else:
                    print("Not in order.")
            except ValueError:
                print("Enter a valid number.")
        elif op == "4":
            app.order.show_order()
        elif op == "5":
            if len(app.order.cart) == 0:
                print("Add something first.")
            else:
                app.order.show_order()
                app.save_order()
                print("Order done! Next customer:")
                app.ask_order_type()
        elif op == "6":
            app.show_history()
        elif op == "7":
            print("Byeeeeeeeeeeeeeee")
            break
        else:
            print("Pick 1 to 7.")


main()