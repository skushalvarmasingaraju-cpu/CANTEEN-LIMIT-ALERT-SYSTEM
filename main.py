# Canteen Limit Alert System
# Student: SINGARAJU KUSHAL VARMA | Roll No: 26TEU06R524
import os
from limits import check_order, update_stock
from errors import LimitExceededError

DATA_FILE = "canteen.txt"

def load_data():
    items = {}
    orders = []
    if not os.path.exists(DATA_FILE):
        return items, orders
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split("|")
            if not parts or not parts[0]:
                continue
            if parts[0] == "ITEM" and len(parts) == 5:
                _, name, price, limit, sold = parts
                items[name] = {
                    "name": name, "price": float(price),
                    "limit": int(limit), "sold": int(sold)
                }
            elif parts[0] == "ORDER" and len(parts) == 5:
                _, token, name, qty, total = parts
                orders.append({
                    "token": token, "name": name,
                    "qty": int(qty), "total": float(total)
                })
    return items, orders

def save_data(items, orders):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        for item in items.values():
            file.write(
                f"ITEM|{item['name']}|{item['price']}|"
                f"{item['limit']}|{item['sold']}\n"
            )
        for order in orders:
            file.write(
                f"ORDER|{order['token']}|{order['name']}|"
                f"{order['qty']}|{order['total']}\n"
            )

def show_menu(items):
    print("\n------ CANTEEN MENU / STOCK ------")
    for item in items.values():
        remaining = item["limit"] - item["sold"]
        print(
            f"{item['name']:<12} Rs.{item['price']:<6.2f} "
            f"Sold: {item['sold']}/{item['limit']} "
            f"Remaining: {remaining}"
        )

def place_order(items, orders):
    show_menu(items)
    name = input("Enter item name: ").strip().title()
    if name not in items:
        print("Item not found. Please choose an item from the menu.")
        return

    try:
        quantity = int(input("Enter quantity: "))
        item = items[name]
        warning, limit_reached = check_order(item, quantity)
        total = item["price"] * quantity
        token = f"T{len(orders) + 1:03d}"

        # Stock is updated only after all validations pass.
        warning, limit_reached = update_stock(item, quantity)
        orders.append({
            "token": token, "name": name,
            "qty": quantity, "total": total
        })
        save_data(items, orders)

        print(f"\nOrder successful! Token: {token}")
        print(f"Item: {name} | Quantity: {quantity} | Total: Rs.{total:.2f}")
        if warning and not limit_reached:
            print("WARNING: This item has reached 80% or more of its daily limit.")
        if limit_reached:
            print("ALERT: Daily limit reached. Further orders will be blocked.")
    except ValueError as error:
        print(f"Invalid input: {error}")
    except LimitExceededError as error:
        print(f"LIMIT ALERT: {error}")

def view_orders(orders):
    print("\n------ TODAY'S TOKENS ------")
    if not orders:
        print("No orders placed yet.")
        return
    for order in orders:
        print(
            f"{order['token']} | {order['name']} | "
            f"Qty: {order['qty']} | Rs.{order['total']:.2f}"
        )

def close_day(items, orders):
    total = sum(order["total"] for order in orders)
    print("\n========== DAILY CLOSING ==========")
    print(f"Total orders: {len(orders)}")
    print(f"Total sales: Rs.{total:.2f}")
    print("\nItem-wise stock:")
    for item in items.values():
        print(
            f"{item['name']}: {item['sold']} sold "
            f"out of {item['limit']}"
        )
    print("Day closing summary displayed. Data remains saved in canteen.txt.")

def main():
    items, orders = load_data()
    if not items:
        print("No menu data found. Add sample items to canteen.txt first.")
        return

    while True:
        print("\n===== CANTEEN LIMIT ALERT SYSTEM =====")
        print("1. View menu and stock")
        print("2. Place order / Generate token")
        print("3. View all tokens")
        print("4. Close day / Sales summary")
        print("5. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            show_menu(items)
        elif choice == "2":
            place_order(items, orders)
        elif choice == "3":
            view_orders(orders)
        elif choice == "4":
            close_day(items, orders)
        elif choice == "5":
            save_data(items, orders)
            print("Thank you. Data saved. Goodbye!")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 5.")

if __name__ == "__main__":
    main()
