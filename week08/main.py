
from cafe import Order, CATEGORIES
from storage import load_menu, save_menu, append_order, load_orders, write_report


def show_history(orders):
    if not orders:
        print("No orders yet.")
        return

    for order_id, customer, items, total in orders:
        count = sum(items.values())
        print(f"{order_id} | {customer} | {count} items | {total:.2f} TRY")


def make_report(menu, orders):
    revenue = sum(order[3] for order in orders)
    count = len(orders)

    if count > 0:
        average = revenue / count
    else:
        average = 0

    sold_items = {}
    category_totals = {category: 0 for category in CATEGORIES}

    for order in orders:
        items = order[2]

        for code, quantity in items.items():
            sold_items[code] = sold_items.get(code, 0) + quantity

            if code in menu:
                category = menu[code].category
                category_totals[category] += quantity

    lines = [
        f"Orders: {count}",
        f"Revenue: {revenue:.2f} TRY",
        f"Average order: {average:.2f} TRY"
    ]

    if sold_items:
        best_code = max(sold_items, key=sold_items.get)
        best_name = menu[best_code].name if best_code in menu else best_code
        lines.append(f"Best seller: {best_name} ({sold_items[best_code]})")
    else:
        lines.append("Best seller: None")

    lines.append("Items sold by category:")

    for category, quantity in category_totals.items():
        lines.append(f"  {category}: {quantity}")

    low_stock = []

    for item in menu.values():
        if item.stock < 5:
            low_stock.append(f"{item.name} ({item.stock})")

    if low_stock:
        lines.append("Low stock: " + ", ".join(low_stock))
    else:
        lines.append("Low stock: none")

    return lines


def main():
    try:
        menu = load_menu()
    except FileNotFoundError:
        print("data/menu.txt not found. Create it first.")
        return

    orders = load_orders()

    print(f"Campus Cafe Order Desk - {len(menu)} items loaded")

    while True:
        command = input("\nmenu / order / history / report / quit: ").strip().lower()

        if command == "menu":
            for item in menu.values():
                print(item)

        elif command == "order":
            customer = input("Customer name: ").strip()

            if customer == "":
                print("Customer name cannot be empty.")
                continue

            order = Order(len(orders) + 1, customer)

            while True:
                code = input("Item code (or done): ").strip().upper()

                if code == "DONE":
                    break

                if code not in menu:
                    print("Unknown code.")
                    continue

                try:
                    quantity = int(input("Quantity: "))
                except ValueError:
                    print("Enter a whole number.")
                    continue

                if quantity < 1:
                    print("Quantity must be at least 1.")
                    continue

                item = menu[code]

                if not item.can_sell(quantity):
                    print(f"Not enough stock. Available: {item.stock}")
                    continue

                order.add(item, quantity)
                print(f"Added: {quantity} x {item.name}")

            if not order.lines:
                print("Order cancelled (no items).")
            else:
                print(order.receipt())
                append_order(order)
                save_menu(menu)
                orders = load_orders()

        elif command == "history":
            show_history(orders)

        elif command == "report":
            report_lines = make_report(menu, orders)

            for line in report_lines:
                print(line)

            write_report(report_lines)
            print("Report saved to data/report.txt")

        elif command == "quit":
            print("Goodbye.")
            break

        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()
