
from pathlib import Path
from cafe import MenuItem, CATEGORIES

DATA = Path(__file__).resolve().parent / "data"


def load_menu():
    menu = {}
    file = DATA / "menu.txt"

    with open(file, "r") as f:
        for number, line in enumerate(f, 1):
            parts = line.strip().split("|")

            if len(parts) != 5:
                print(f"Skipped line {number}: {line.strip()}")
                continue

            code, name, category, price, stock = parts

            try:
                price = float(price)
                stock = int(stock)
            except ValueError:
                print(f"Skipped line {number}: {line.strip()}")
                continue

            if category not in CATEGORIES or price < 0 or stock < 0:
                print(f"Skipped line {number}: {line.strip()}")
                continue

            item = MenuItem(code.upper(), name, category, price, stock)
            menu[item.code] = item

    return menu


def save_menu(menu):
    file = DATA / "menu.txt"

    with open(file, "w") as f:
        for item in menu.values():
            f.write(item.to_line() + "\n")


def append_order(order):
    file = DATA / "orders.txt"

    with open(file, "a") as f:
        f.write(order.to_line() + "\n")


def load_orders():
    file = DATA / "orders.txt"
    orders = []

    if not file.exists():
        return orders

    with open(file, "r") as f:
        for line in f:
            parts = line.strip().split("|")

            if len(parts) != 4:
                continue

            try:
                order_id, customer, items, total = parts
                item_dict = {}

                for pair in items.split(","):
                    code, quantity = pair.split(":")
                    item_dict[code] = int(quantity)

                orders.append(
                    (int(order_id), customer, item_dict, float(total))
                )
            except ValueError:
                continue

    return orders


def write_report(lines):
    file = DATA / "report.txt"

    with open(file, "w") as f:
        for line in lines:
            f.write(line + "\n")
