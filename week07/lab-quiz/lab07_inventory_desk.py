products = {
    "P01": {"name": "Laptop", "price": 25000, "stock": 10},
    "P02": {"name": "Mouse", "price": 500, "stock": 20},
    "P03": {"name": "Keyboard", "price": 1000, "stock": 15}
}

while True:
    print("\n1. Show Stock")
    print("2. Sell Items")
    print("3. Restock Items")
    print("4. Print Report")
    print("5. Exit")

    choice = input("Choose: ")

    if choice == "1":
        print(products)

    elif choice == "2":
        code = input("Product code: ")
        amount = int(input("Quantity: "))
        if code in products and products[code]["stock"] >= amount:
            products[code]["stock"] -= amount
            print("Sale successful!")
        else:
            print("Not enough stock or invalid code!")

    elif choice == "3":
        code = input("Product code: ")
        amount = int(input("Quantity: "))
        if code in products:
            products[code]["stock"] += amount
            print("Restock successful!")
        else:
            print("Product not found!")

    elif choice == "4":
        for code, p in products.items():
            print(code, p["name"], p["price"], p["stock"])

    elif choice == "5":
        break
